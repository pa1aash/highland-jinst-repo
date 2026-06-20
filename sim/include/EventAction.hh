// EventAction --- per-primary projected kink angle (S3).
// SteppingAction sets the primary's momentum direction at target entry and at
// target exit; at end of event the two projected kink angles (x-z and y-z
// planes) are computed and filled into the G4AnalysisManager ntuple.
#ifndef MCS_EVENTACTION_HH
#define MCS_EVENTACTION_HH

#include "G4UserEventAction.hh"
#include "G4ThreeVector.hh"
#include "globals.hh"

class EventAction : public G4UserEventAction {
 public:
  EventAction() = default;
  ~EventAction() override = default;

  void BeginOfEventAction(const G4Event*) override;
  void EndOfEventAction(const G4Event*) override;

  void SetEntryDir(const G4ThreeVector& d) { fEntryDir = d; fHasEntry = true; }
  void SetExitDir(const G4ThreeVector& d) { fExitDir = d; fHasExit = true; }
  // PLA path length per primary (geometry probe: t = integral chi dz).
  void AddPathLen(G4double dl) { fPathLenPLA += dl; }

 private:
  G4ThreeVector fEntryDir;
  G4ThreeVector fExitDir;
  G4bool fHasEntry = false;
  G4bool fHasExit = false;
  G4double fPathLenPLA = 0.;  // mm of target material traversed by the primary
};

#endif  // MCS_EVENTACTION_HH
