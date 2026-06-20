// DetectorConstruction --- vacuum world + a single target slab (S3).
// Validation target: homogeneous PLA G4Box. Thickness, material and in-target
// max step length are macro parameters (G4GenericMessenger). Swappable for STL
// lattices in S4 via a CADMesh loader (not on the S3 critical path).
#ifndef MCS_DETECTORCONSTRUCTION_HH
#define MCS_DETECTORCONSTRUCTION_HH

#include "G4VUserDetectorConstruction.hh"
#include "globals.hh"

class G4VPhysicalVolume;
class G4Material;
class G4GenericMessenger;

class DetectorConstruction : public G4VUserDetectorConstruction {
 public:
  DetectorConstruction();
  ~DetectorConstruction() override;

  G4VPhysicalVolume* Construct() override;

  // Accessors used by RunAction for the run-metadata sidecar.
  const G4VPhysicalVolume* GetTargetPV() const { return fTargetPV; }
  G4double GetThickness() const { return fThickness; }
  G4double GetMaxStep() const { return fMaxStep; }
  G4String GetMaterialName() const { return fMaterialName; }
  G4double GetTargetX0() const { return fTargetX0; }            // mm, from GetRadlen()
  G4double GetTargetDensity() const { return fTargetDensity; }  // g/cm3

 private:
  void DefineMaterials();
  void DefineCommands();
  G4Material* ResolveMaterial(const G4String& name);

  G4GenericMessenger* fMessenger = nullptr;
  G4VPhysicalVolume* fTargetPV = nullptr;

  // Macro-tunable parameters (defaults = headline Highland-check point).
  G4double fThickness;     // target depth along beam (z)
  G4double fMaxStep;       // G4UserLimits max step in the target
  G4String fMaterialName;  // "PLA" or any NIST name (e.g. G4_Galactic)

  // Filled at Construct() time for the metadata sidecar.
  G4double fTargetX0 = 0.;
  G4double fTargetDensity = 0.;
};

#endif  // MCS_DETECTORCONSTRUCTION_HH
