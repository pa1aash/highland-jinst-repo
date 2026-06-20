// VoxelParam --- flat G4 parameterisation of a binary (PLA/vacuum) voxel field
// (S5.5, for the high-facet Voronoi geometry per the S4 decision). Reads an
// N^3 uint8 field from <path> (0=void, 1=solid) plus a <path>.meta text sidecar
// "N voxel_mm cell_mm". Each parameterised copy is one cubic voxel; its material
// is PLA where the field is solid, vacuum otherwise.
#ifndef MCS_VOXELPARAM_HH
#define MCS_VOXELPARAM_HH

#include <vector>

#include "G4VPVParameterisation.hh"
#include "globals.hh"

class G4Material;
class G4VPhysicalVolume;
class G4Box;

class VoxelParam : public G4VPVParameterisation {
 public:
  VoxelParam(const G4String& path, G4Material* solid, G4Material* voidMat);
  ~VoxelParam() override = default;

  void ComputeTransformation(const G4int copyNo,
                             G4VPhysicalVolume* physVol) const override;
  G4Material* ComputeMaterial(const G4int copyNo, G4VPhysicalVolume* physVol,
                              const G4VTouchable* parentTouch = nullptr) override;

  G4int GetN() const { return fN; }
  G4double GetVoxelSize() const { return fVoxel; }
  G4double GetCellSize() const { return fCell; }

 private:
  G4int fN = 0;
  G4double fVoxel = 0.;   // voxel edge (mm)
  G4double fCell = 0.;    // provenance: lattice cell (mm)
  G4double fOrigin = 0.;  // -0.5*N*voxel (block centred at origin)
  G4Material* fSolid = nullptr;
  G4Material* fVoid = nullptr;
  std::vector<unsigned char> fField;  // N^3, ordering ix*N*N + iy*N + iz
};

#endif  // MCS_VOXELPARAM_HH
