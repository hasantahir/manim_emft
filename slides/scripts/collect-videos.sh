#!/usr/bin/env bash
# Copy rendered ENG3023 Manim and Blender MP4s into slides/public/videos/ with
# the exact filenames expected by the Slidev decks, and optionally build poster
# frames for any video missing one.
#
# Usage:
#   sh slides/scripts/collect-videos.sh [--quality 1080p60] [--blender-dir DIR] [--posters]
#
# By default it searches:
#   - Manim renders in   <repo>/media/videos/<module>/<quality>/<Scene>.mp4
#   - Blender renders in <blender-dir>/<Scene>-Blender.mp4 (default: <repo>/media/blender)
#     and falls back to the Manim render if a Blender render is not present.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SLIDES_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
REPO_DIR="$(cd "$SLIDES_DIR/.." && pwd)"

QUALITY="1080p60"
BLENDER_DIR="$REPO_DIR/media/blender"
MAKE_POSTERS=0

while [ $# -gt 0 ]; do
  case "$1" in
    --quality) QUALITY="$2"; shift 2 ;;
    --blender-dir) BLENDER_DIR="$2"; shift 2 ;;
    --posters) MAKE_POSTERS=1; shift ;;
    -h|--help)
      sed -n '2,12p' "$0"
      exit 0
      ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
done

# Format: folder | target_stem | module | scene | is_blender
MANIFEST=(
  "lecture1|L1-1-CommonImpedanceCoupling|l1_coupling|CommonImpedanceCoupling|0"
  "lecture1|L1-2-ElectricFieldCoupling|l1_coupling|ElectricFieldCoupling|0"
  "lecture1|L1-3-MagneticFieldCoupling|l1_coupling|MagneticFieldCoupling|0"
  "lecture1|L1-4-RadiatedCoupling|l1_coupling|RadiatedCoupling|0"
  "lecture1|L1-5-TrapezoidSpectrum|l1_spectrum|TrapezoidSpectrum|0"
  "lecture1|L1-6-RiseTimeEffect|l1_spectrum|RiseTimeEffect|0"
  "part2|P2-07-FluxIntegral-Blender|l2_gauss|FluxIntegral|1"
  "part2|P2-08-GaussLaw|l2_gauss|GaussLaw|0"
  "part2|P2-09-LineChargeGauss-Blender|l2_gauss|LineChargeGauss|1"
  "part2|P2-10-GaussMagnetic|l2_gauss|GaussMagnetic|0"
  "part2|P2-11-AmpereCirculation|l2_laws|AmpereCirculation|0"
  "part2|P2-12-FaradayLaw-Blender|l2_laws|FaradayLaw|1"
  "part2|P2-13-DisplacementCurrent-Blender|l2_laws|DisplacementCurrent|1"
  "part2|P2-14-Divergence|l2_operators|Divergence|0"
  "part2|P2-15-Curl|l2_operators|Curl|0"
  "part2|P2-16-IntegralTheorems|l2_operators|IntegralTheorems|0"
  "part2|P2-17-Phasors|l2_frequency|Phasors|0"
  "part2|P2-18-ConductionDisplacement|l2_frequency|ConductionDisplacement|0"
  "part2|P2-19-MaxwellCouplingMap|l2_frequency|MaxwellCouplingMap|0"
  "part3|P3-20-LeapfrogWave-Blender|l3_waves|LeapfrogWave|1"
  "part3|P3-21-WaveEquationBeads|l3_waves|WaveEquationBeads|0"
  "part3|P3-22-TravellingWave|l3_waves|TravellingWave|0"
  "part3|P3-23-IntrinsicImpedance-Blender|l3_waves|IntrinsicImpedance|1"
  "part3|P3-24-PoyntingVector-Blender|l3_waves|PoyntingVector|1"
  "part3|P3-25-PropagationSpiral-Blender|l3_lossy|PropagationSpiral|1"
  "part3|P3-26-LossTangent|l3_lossy|LossTangent|0"
  "part3|P3-27-SkinDepth|l3_lossy|SkinDepth|0"
  "part3|P3-28-ReflectionBoundary|l3_shielding|ReflectionBoundary|0"
  "part3|P3-29-ReflectionLoss|l3_shielding|ReflectionLoss|0"
  "part3|P3-30-AbsorptionLoss|l3_shielding|AbsorptionLoss|0"
  "part3|P3-31-ShieldingEffectiveness|l3_shielding|ShieldingEffectiveness|0"
  "part3|P3-32-SlotLeakage-Blender|l3_shielding|SlotLeakage|1"
  "part4|P4-33-PillboxBoundary|l4_boundary|PillboxBoundary|0"
  "part4|P4-34-FieldLineRefraction|l4_boundary|FieldLineRefraction|0"
  "part4|P4-35-ConductorBoundary|l4_boundary|ConductorBoundary|0"
  "part4|P4-36-LaplaceRelaxation|l4_boundary|LaplaceRelaxation|0"
  "part4|P4-37-Uniqueness|l4_boundary|Uniqueness|0"
  "part4|P4-38-MethodOfImages|l4_boundary|MethodOfImages|0"
  "part4|P4-39-SeparationOfVariables|l4_boundary|SeparationOfVariables|0"
  "part4|P4-40-PoissonCurvature|l4_boundary|PoissonCurvature|0"
  "part5|P5-41-ReflectionOnLine|l5_smith|ReflectionOnLine|0"
  "part5|P5-42-MobiusMap|l5_smith|MobiusMap|0"
  "part5|P5-43-ReadingTheChart|l5_smith|ReadingTheChart|0"
  "part5|P5-44-LineRotation|l5_smith|LineRotation|0"
  "part5|P5-45-AdmittanceChart|l5_smith|AdmittanceChart|0"
  "part5|P5-46-ElementMoves|l5_smith|ElementMoves|0"
  "part5|P5-47-LNetworkMatch|l5_smith|LNetworkMatch|0"
  "part5|P5-48-SingleStubMatch|l5_smith|SingleStubMatch|0"
  "part5|P5-49-MatchBandwidth|l5_smith|MatchBandwidth|0"
  "part5|P5-50-TutorialMatch|l5_smith|TutorialMatch|0"
  "part6|P6-51-KinkRadiation|l6_antennas|KinkRadiation|0"
  "part6|P6-52-RetardedPotential|l6_antennas|RetardedPotential|0"
  "part6|P6-53-NearFarField|l6_antennas|NearFarField|0"
  "part6|P6-54-DipoleFieldLines|l6_antennas|DipoleFieldLines|0"
  "part6|P6-55-RadiationPattern-Blender|l6_antennas|RadiationPattern|1"
  "part6|P6-56-RadiatedPower-Blender|l6_antennas|RadiatedPower|1"
  "part6|P6-57-HalfWaveDipole-Blender|l6_antennas|HalfWaveDipole|1"
  "part6|P6-58-Directivity|l6_antennas|Directivity|0"
  "part6|P6-59-TwoElementArray-Blender|l6_antennas|TwoElementArray|1"
  "part6|P6-60-CommonModeRadiation-Blender|l6_antennas|CommonModeRadiation|1"
  "part6|P6-61-FriisLink|l6_antennas|FriisLink|0"
  "tutorial3|T3-1-BoxMode|t3_package|BoxMode|0"
  "tutorial3|T3-2-DifferentialPickup|t3_package|DifferentialPickup|0"
  "tutorial3|T3-3-CouplingMap|t3_package|CouplingMap|0"
  "tutorial3|T3-4-AvoidedCrossing|t3_package|AvoidedCrossing|0"
  "tutorial4|T4-1-DataSpectrum-Blender|t4_usb_wifi|DataSpectrum|1"
  "tutorial4|T4-2-NoiseFloor-Blender|t4_usb_wifi|NoiseFloor|1"
  "tutorial4|T4-3-ConnectorLeak-Blender|t4_usb_wifi|ConnectorLeak|1"
  "tutorial4|T4-4-RangeLoss-Blender|t4_usb_wifi|RangeLoss|1"
  "tutorial6|T6-1-SatelliteCable-Blender|t6_overlays|SatelliteCable|1"
  "tutorial6|T6-2-ConstellationSum-Blender|t6_overlays|ConstellationSum|1"
  "tutorial6|T6-3-BeamCrossing-Blender|t6_overlays|BeamCrossing|1"
  "tutorial6|T6-4-DataLoss-Blender|t6_overlays|DataLoss|1"
)

copied=0
missing=0
for entry in "${MANIFEST[@]}"; do
  IFS='|' read -r folder stem module scene is_blender <<< "$entry"
  out_dir="$SLIDES_DIR/public/videos/$folder"
  dst="$out_dir/$stem.mp4"
  mkdir -p "$out_dir/posters"

  src=""
  if [ "$is_blender" = "1" ]; then
    for cand in "$BLENDER_DIR/$stem.mp4" "$BLENDER_DIR/${scene}-Blender.mp4"; do
      if [ -f "$cand" ]; then src="$cand"; break; fi
    done
  fi
  if [ -z "$src" ]; then
    cand="$REPO_DIR/media/videos/$module/$QUALITY/$scene.mp4"
    [ -f "$cand" ] && src="$cand"
  fi

  if [ -n "$src" ]; then
    cp "$src" "$dst"
    copied=$((copied + 1))
    echo "COPIED  $folder/$stem.mp4  <-  ${src#$REPO_DIR/}"
    if [ "$MAKE_POSTERS" = "1" ] && [ ! -f "$out_dir/posters/$stem.jpg" ]; then
      ffmpeg -y -ss 20 -i "$dst" -frames:v 1 -vf "scale=1280:-1" "$out_dir/posters/$stem.jpg" >/dev/null 2>&1 \
        || ffmpeg -y -sseof -3 -i "$dst" -frames:v 1 -vf "scale=1280:-1" "$out_dir/posters/$stem.jpg" >/dev/null 2>&1
    fi
  else
    missing=$((missing + 1))
    echo "MISSING $folder/$stem.mp4  (render: uv run manim -qh eng3023/$module.py $scene)"
  fi
done

echo ""
echo "Summary: $copied copied, $missing missing (out of ${#MANIFEST[@]})."
