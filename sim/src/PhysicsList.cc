// PhysicsList implementation (S3) --- LOCKED configuration.
#include "PhysicsList.hh"

#include "G4EmStandardPhysics_option4.hh"
#include "G4StepLimiterPhysics.hh"
#include "G4SystemOfUnits.hh"

PhysicsList::PhysicsList(G4int verbose) : FTFP_BERT(verbose) {
  // Replace FTFP_BERT's default EM (option0) with option4: the high-accuracy
  // EM physics that configures WentzelVI multiple scattering + single Coulomb
  // scattering (G4eCoulombScatteringModel) for protons/hadrons --- the
  // tail-trustworthy MSC split this study is locked to.
  ReplacePhysics(new G4EmStandardPhysics_option4(verbose));

  // Make the in-target G4UserLimits max step actually bite.
  RegisterPhysics(new G4StepLimiterPhysics());

  // Default production range cut (overridable from the macro via /run/setCut).
  SetDefaultCutValue(0.05 * mm);
}

void PhysicsList::SetCuts() {
  // Honour SetDefaultCutValue / any /run/setCut, then let FTFP_BERT apply.
  FTFP_BERT::SetCuts();
}
