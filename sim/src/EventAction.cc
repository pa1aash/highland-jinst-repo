// EventAction implementation (S3).
#include "EventAction.hh"

#include <cmath>

#include "G4AnalysisManager.hh"
#include "G4Event.hh"

void EventAction::BeginOfEventAction(const G4Event*) {
  fHasEntry = false;
  fHasExit = false;
  fPathLenPLA = 0.;
}

void EventAction::EndOfEventAction(const G4Event*) {
  if (!(fHasEntry && fHasExit)) return;  // primary must traverse the target

  // Projected kink angle = exit minus entry projected angle, per plane.
  const G4double thetax = std::atan2(fExitDir.x(), fExitDir.z()) -
                          std::atan2(fEntryDir.x(), fEntryDir.z());
  const G4double thetay = std::atan2(fExitDir.y(), fExitDir.z()) -
                          std::atan2(fEntryDir.y(), fEntryDir.z());

  auto am = G4AnalysisManager::Instance();
  am->FillNtupleDColumn(0, thetax);
  am->FillNtupleDColumn(1, thetay);
  am->FillNtupleDColumn(2, fPathLenPLA);  // PLA path length (geometry probe)
  am->AddNtupleRow();
}
