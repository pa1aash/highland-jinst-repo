// SteppingAction implementation (S3).
#include "SteppingAction.hh"

#include "DetectorConstruction.hh"
#include "EventAction.hh"
#include "G4Step.hh"
#include "G4Track.hh"
#include "G4VPhysicalVolume.hh"

SteppingAction::SteppingAction(EventAction* evt,
                               const DetectorConstruction* det)
    : fEventAction(evt), fDetector(det) {}

void SteppingAction::UserSteppingAction(const G4Step* step) {
  if (step->GetTrack()->GetParentID() != 0) return;  // primary only

  const G4VPhysicalVolume* target = fDetector->GetTargetPV();
  auto preVol = step->GetPreStepPoint()->GetPhysicalVolume();
  auto postVol = step->GetPostStepPoint()->GetPhysicalVolume();

  // Entering the target: record incident direction (= entry momentum dir).
  if (preVol != target && postVol == target) {
    fEventAction->SetEntryDir(step->GetPostStepPoint()->GetMomentumDirection());
  }
  // Leaving the target: record the accumulated exit direction.
  if (preVol == target && postVol != target) {
    fEventAction->SetExitDir(step->GetPostStepPoint()->GetMomentumDirection());
  }
}
