// DetectorConstruction implementation (S3).
#include "DetectorConstruction.hh"

#include "G4Box.hh"
#include "G4GenericMessenger.hh"
#include "G4LogicalVolume.hh"
#include "G4Material.hh"
#include "G4NistManager.hh"
#include "G4PVPlacement.hh"
#include "G4SystemOfUnits.hh"
#include "G4UserLimits.hh"
#include "G4VisAttributes.hh"
#include "G4ios.hh"

DetectorConstruction::DetectorConstruction()
    : fThickness(16. * mm),        // headline Highland-check point (t/X0 ~ 0.05)
      fMaxStep(0.1 * mm),          // locked in-target max step (macro-tunable)
      fMaterialName("PLA") {
  DefineMaterials();
  DefineCommands();
}

DetectorConstruction::~DetectorConstruction() { delete fMessenger; }

void DetectorConstruction::DefineMaterials() {
  auto nist = G4NistManager::Instance();
  // PLA repeat unit C3H4O2, density 1.24 g/cm^3 (build only if not present).
  if (!G4Material::GetMaterial("PLA", false)) {
    auto pla = new G4Material("PLA", 1.24 * g / cm3, 3);
    pla->AddElement(nist->FindOrBuildElement("C"), 3);
    pla->AddElement(nist->FindOrBuildElement("H"), 4);
    pla->AddElement(nist->FindOrBuildElement("O"), 2);
  }
  nist->FindOrBuildMaterial("G4_Galactic");  // vacuum (world + empty-frame)
  nist->FindOrBuildMaterial("G4_AIR");
}

G4Material* DetectorConstruction::ResolveMaterial(const G4String& name) {
  if (name == "PLA") return G4Material::GetMaterial("PLA");
  auto mat = G4NistManager::Instance()->FindOrBuildMaterial(name);
  if (!mat) {
    G4Exception("DetectorConstruction::ResolveMaterial", "mat001",
                FatalException, ("unknown material: " + name).c_str());
  }
  return mat;
}

G4VPhysicalVolume* DetectorConstruction::Construct() {
  auto vacuum = G4Material::GetMaterial("G4_Galactic");
  auto target = ResolveMaterial(fMaterialName);
  fTargetX0 = target->GetRadlen();                 // mm  (used in Highland)
  fTargetDensity = target->GetDensity() / (g / cm3);

  // World: vacuum, so the only scattering is in the target (clean Highland test).
  const G4double worldXY = 300. * mm, worldZ = 500. * mm;
  auto worldSolid = new G4Box("World", worldXY, worldXY, worldZ);
  auto worldLV = new G4LogicalVolume(worldSolid, vacuum, "World");
  worldLV->SetVisAttributes(G4VisAttributes::GetInvisible());
  auto worldPV = new G4PVPlacement(nullptr, {}, worldLV, "World", nullptr,
                                   false, 0, true);

  // Target slab centred at the origin; beam enters at -z face, exits at +z face.
  const G4double tgtXY = 200. * mm;  // wide enough that no primary escapes laterally
  auto tgtSolid = new G4Box("Target", tgtXY, tgtXY, 0.5 * fThickness);
  auto tgtLV = new G4LogicalVolume(tgtSolid, target, "Target");
  tgtLV->SetUserLimits(new G4UserLimits(fMaxStep));  // enforced by StepLimiterPhysics
  auto vis = new G4VisAttributes(G4Colour(0.2, 0.6, 0.9, 0.3));
  vis->SetForceSolid(true);
  tgtLV->SetVisAttributes(vis);
  fTargetPV = new G4PVPlacement(nullptr, {}, tgtLV, "Target", worldLV, false, 0,
                                true);

  G4cout << "[DetectorConstruction] target=" << fMaterialName
         << "  thickness=" << fThickness / mm << " mm"
         << "  rho=" << fTargetDensity << " g/cm3"
         << "  X0=" << fTargetX0 / mm << " mm"
         << "  t/X0=" << fThickness / fTargetX0
         << "  maxStep=" << fMaxStep / mm << " mm" << G4endl;
  return worldPV;
}

void DetectorConstruction::DefineCommands() {
  fMessenger = new G4GenericMessenger(this, "/mcs/det/", "target geometry");
  fMessenger->DeclarePropertyWithUnit("thickness", "mm", fThickness,
                                      "target depth along the beam (z)");
  fMessenger->DeclarePropertyWithUnit("maxStep", "mm", fMaxStep,
                                      "max step length inside the target");
  fMessenger->DeclareProperty("material", fMaterialName,
                              "target material: PLA or any NIST name "
                              "(G4_Galactic = empty-frame)");
}
