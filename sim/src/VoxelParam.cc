// VoxelParam implementation (S5.5).
#include "VoxelParam.hh"

#include <algorithm>
#include <fstream>
#include <sstream>

#include "G4SystemOfUnits.hh"
#include "G4ThreeVector.hh"
#include "G4VPhysicalVolume.hh"
#include "G4ios.hh"

VoxelParam::VoxelParam(const G4String& path, G4Material* solid,
                       G4Material* voidMat)
    : fSolid(solid), fVoid(voidMat) {
  // sidecar: "N voxel_mm cell_mm"
  std::ifstream meta((path + ".meta").c_str());
  if (!meta) {
    G4Exception("VoxelParam", "vox001", FatalException,
                ("missing voxel meta sidecar: " + path + ".meta").c_str());
  }
  G4double voxel_mm = 0., cell_mm = 0.;
  meta >> fN >> voxel_mm >> cell_mm;
  fVoxel = voxel_mm * mm;
  fCell = cell_mm * mm;
  fOrigin = -0.5 * fN * fVoxel;

  const size_t ntot = (size_t)fN * fN * fN;
  fField.resize(ntot);
  std::ifstream raw(path.c_str(), std::ios::binary);
  if (!raw) {
    G4Exception("VoxelParam", "vox002", FatalException,
                ("missing voxel field: " + path).c_str());
  }
  raw.read(reinterpret_cast<char*>(fField.data()), (std::streamsize)ntot);
  if ((size_t)raw.gcount() != ntot) {
    G4Exception("VoxelParam", "vox003", FatalException,
                "voxel field shorter than N^3");
  }
  G4cout << "[VoxelParam] loaded " << fN << "^3 voxels, solid frac="
         << (double)std::count(fField.begin(), fField.end(), (unsigned char)1) /
                (double)ntot
         << G4endl;
}

void VoxelParam::ComputeTransformation(const G4int copyNo,
                                       G4VPhysicalVolume* physVol) const {
  const G4int ix = copyNo / (fN * fN);
  const G4int iy = (copyNo / fN) % fN;
  const G4int iz = copyNo % fN;
  const G4double c = fOrigin + 0.5 * fVoxel;
  physVol->SetTranslation(G4ThreeVector(c + ix * fVoxel, c + iy * fVoxel,
                                        c + iz * fVoxel));
}

G4Material* VoxelParam::ComputeMaterial(const G4int copyNo,
                                        G4VPhysicalVolume* /*physVol*/,
                                        const G4VTouchable* /*parentTouch*/) {
  return fField[(size_t)copyNo] ? fSolid : fVoid;
}
