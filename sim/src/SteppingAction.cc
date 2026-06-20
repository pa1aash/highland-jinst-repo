// SteppingAction implementation (S5.5).
//
// Geometry-agnostic kink scoring by z-plane crossing (planes at z = -/+ 0.5*depth):
// identical to the S3 slab-face scoring for the slab (Highland-regression
// preserved) and well-defined for the tiled/voxel lattice (where the primary
// enters/leaves material many times). Also accumulates the primary's PLA path
// length (t = integral chi dz, the geometry probe) and, in reflective single-cell
// mode, specularly folds the primary at the transverse container walls.
#include "SteppingAction.hh"

#include <cmath>

#include "DetectorConstruction.hh"
#include "EventAction.hh"
#include "G4Material.hh"
#include "G4Step.hh"
#include "G4Track.hh"

SteppingAction::SteppingAction(EventAction* evt,
                               const DetectorConstruction* det)
    : fEventAction(evt), fDetector(det) {}

void SteppingAction::UserSteppingAction(const G4Step* step) {
  auto track = step->GetTrack();
  if (track->GetParentID() != 0) return;  // primary only

  const G4double halfDepth = 0.5 * fDetector->GetTargetDepth();
  const auto pre = step->GetPreStepPoint();
  const auto post = step->GetPostStepPoint();
  const G4double z0 = pre->GetPosition().z();
  const G4double z1 = post->GetPosition().z();

  // Entry plane z = -halfDepth: record the incident direction.
  if (z0 < -halfDepth && z1 >= -halfDepth)
    fEventAction->SetEntryDir(post->GetMomentumDirection());
  // Exit plane z = +halfDepth: record the outgoing direction.
  if (z0 < halfDepth && z1 >= halfDepth)
    fEventAction->SetExitDir(post->GetMomentumDirection());

  // PLA path length: add the step length when the step is INSIDE target material.
  auto preMat = pre->GetMaterial();
  if (preMat && preMat->GetName() == fDetector->GetMaterialName())
    fEventAction->AddPathLen(step->GetStepLength());

  // Reflective single transverse cell: specularly fold the primary at the cell
  // walls x,y = +/- cell/2 so a one-cell block mimics an extended lattice.
  if (fDetector->GetReflective()) {
    const G4double half = 0.5 * fDetector->GetCellSize();
    const G4double eps = 1e-7;
    G4ThreeVector dir = track->GetMomentumDirection();
    const G4ThreeVector p = post->GetPosition();
    G4bool fold = false;
    if ((p.x() >= half - eps && dir.x() > 0) ||
        (p.x() <= -half + eps && dir.x() < 0)) { dir.setX(-dir.x()); fold = true; }
    if ((p.y() >= half - eps && dir.y() > 0) ||
        (p.y() <= -half + eps && dir.y() < 0)) { dir.setY(-dir.y()); fold = true; }
    if (fold) track->SetMomentumDirection(dir.unit());
  }
}
