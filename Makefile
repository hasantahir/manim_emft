# ENG3023 Electromagnetic Compatibility — unified build for videos, figures, and slides.
#
# Quick examples:
#   make lecture1                 # render videos + build figures + compile Lecture 1 slides
#   make l3 QUALITY=l             # fast 480p preview build of Lecture 3
#   make l2 BLENDER=1             # use Cycles 3D Blender renders for Lecture 2's 3D scenes
#   make dev-l4                   # present Lecture 4 live in Slidev
#   make pdf-l4                   # export tagged accessible Moodle PDF for Lecture 4
#   make site                     # build full student portal (10 lectures, 6 tutorials + handouts)
#   make moodle                   # pack the course as Moodle backups in slides/dist/moodle/
#   make help                     # list all targets and options

.DEFAULT_GOAL := help
.NOTPARALLEL:

SHELL    := /bin/bash
UV       ?= uv
NPM      ?= npm
PDFLATEX ?= pdflatex
LUALATEX ?= lualatex
PDF2SVG  ?= pdf2svg
FFMPEG   ?= ffmpeg

# Video rendering options:
#   QUALITY = l (480p15) | m (720p30) | h (1080p60, default) | k (2160p60)
#   BLENDER = 0 (use Manim unless a Blender MP4 already exists in media/blender/)
#             1 (render 3D scenes via eng3023/blender/build.sh — needs BPY venv)
#   SAMPLES = Cycles samples per pixel when BLENDER=1 (default 16)
QUALITY  ?= h
BLENDER  ?= 0
SAMPLES  ?= 16
BLENDER_DIR ?= media/blender

ifeq ($(QUALITY),l)
  QUALITY_DIR := 480p15
else ifeq ($(QUALITY),m)
  QUALITY_DIR := 720p30
else ifeq ($(QUALITY),h)
  QUALITY_DIR := 1080p60
else ifeq ($(QUALITY),k)
  QUALITY_DIR := 2160p60
else
  $(error Unknown QUALITY='$(QUALITY)'. Use l, m, h, or k.)
endif

VIDEOS_DIR   := slides/public/videos
FIGURES_DIR  := slides/public/figures
HANDOUTS_DIR := slides/public/handouts
DIST_DIR     := slides/dist
NODE_LOCK    := slides/node_modules/.package-lock.json

DECKS := lecture1 lecture2 lecture3 lecture4 lecture5 lecture6 tutorial1 \
         lecture7 tutorial3 lecture8 tutorial2 lecture9 lecture10 tutorial4 tutorial5 tutorial6 \
         revision1 revision2

ALIAS_lecture1  := l1
ALIAS_lecture2  := l2
ALIAS_lecture3  := l3
ALIAS_lecture4  := l4
ALIAS_lecture5  := l5
ALIAS_lecture6  := l6
ALIAS_tutorial1 := t1
ALIAS_lecture7  := l7
ALIAS_lecture8  := l8
ALIAS_tutorial2 := t2
ALIAS_tutorial3 := t3
ALIAS_lecture9  := l9
ALIAS_lecture10 := l10
ALIAS_tutorial4 := t4
ALIAS_tutorial5 := t5
ALIAS_tutorial6 := t6
ALIAS_revision1 := r1
ALIAS_revision2 := r2

# ---------------------------------------------------------------------------
# Video rules: one real file target per MP4 in slides/public/videos/
# ---------------------------------------------------------------------------

define MANIM_VIDEO
VIDEOS_$(1) += $(VIDEOS_DIR)/$(2)/$(3).mp4
ALL_VIDEOS  += $(VIDEOS_DIR)/$(2)/$(3).mp4

$(VIDEOS_DIR)/$(2)/$(3).mp4: eng3023/$(4).py eng3023/style.py eng3023/common.py
	@mkdir -p "$$(dir $$@)posters"
	@if [ ! -f "media/videos/$(4)/$(QUALITY_DIR)/$(5).mp4" ] || [ "eng3023/$(4).py" -nt "media/videos/$(4)/$(QUALITY_DIR)/$(5).mp4" ]; then \
	  echo "RENDER  [Manim -q$(QUALITY)] eng3023/$(4).py :: $(5)"; \
	  $(UV) run manim -q$(QUALITY) --format=mp4 "eng3023/$(4).py" "$(5)"; \
	fi
	cp "media/videos/$(4)/$(QUALITY_DIR)/$(5).mp4" "$$@"
	@if [ ! -f "$$(dir $$@)posters/$(3).jpg" ] && command -v $(FFMPEG) >/dev/null 2>&1; then \
	  $(FFMPEG) -y -ss 20 -i "$$@" -frames:v 1 -vf "scale=1280:-1" "$$(dir $$@)posters/$(3).jpg" >/dev/null 2>&1 \
	    || $(FFMPEG) -y -sseof -3 -i "$$@" -frames:v 1 -vf "scale=1280:-1" "$$(dir $$@)posters/$(3).jpg" >/dev/null 2>&1 || true; \
	fi
endef

# Blender-capable 3D scenes:
#   BLENDER=1 -> build via eng3023/blender/build.sh
#   BLENDER=0 -> reuse existing media/blender/<Scene>-Blender.mp4 if present, else render Manim fallback
# A Blender video without a 2D fallback: DECK, FOLDER, NAME, BLENDER SCRIPT, OVERLAY FILE, OVERLAY SCENE, FADE START.
# Without BLENDER=1 a finished file in $(BLENDER_DIR) is copied; if there is none, the slide keeps its poster.
define BLENDER_ONLY_VIDEO
VIDEOS_$(1) += $(VIDEOS_DIR)/$(2)/$(3).mp4
ALL_VIDEOS  += $(VIDEOS_DIR)/$(2)/$(3).mp4

$(VIDEOS_DIR)/$(2)/$(3).mp4: eng3023/blender/$(4) eng3023/$(5) eng3023/blender/bl_common.py eng3023/overlay.py eng3023/style.py
	@mkdir -p "$$(dir $$@)posters" "$(BLENDER_DIR)"
	@if [ "$(BLENDER)" = 1 ] && [ ! -f "$(BLENDER_DIR)/$(3).mp4" ]; then \
	  RENDER_FPS=24 RES=67 SAMPLES=5 eng3023/blender/build.sh "$(4)" "$(5)" "$(6)" "$(7)" "$(BLENDER_DIR)/$(3).mp4"; \
	fi
	@if [ -f "$(BLENDER_DIR)/$(3).mp4" ]; then cp "$(BLENDER_DIR)/$(3).mp4" "$$@"; \
	else echo "SKIP    $(3): no 2D version (set BLENDER=1 to render it)"; fi
endef

define BLENDER_VIDEO
VIDEOS_$(1) += $(VIDEOS_DIR)/$(2)/$(3).mp4
ALL_VIDEOS  += $(VIDEOS_DIR)/$(2)/$(3).mp4

ifeq ($(BLENDER),1)
$(VIDEOS_DIR)/$(2)/$(3).mp4: eng3023/blender/$(6) eng3023/$(7) eng3023/blender/bl_common.py eng3023/overlay.py eng3023/style.py
	@mkdir -p "$$(dir $$@)posters" "$(BLENDER_DIR)"
	@if [ ! -f "$(BLENDER_DIR)/$(5)-Blender.mp4" ] || [ "eng3023/blender/$(6)" -nt "$(BLENDER_DIR)/$(5)-Blender.mp4" ] || [ "eng3023/$(7)" -nt "$(BLENDER_DIR)/$(5)-Blender.mp4" ]; then \
	  echo "RENDER  [Blender $(SAMPLES) spp] $(6) + $(7)::$(8)"; \
	  SAMPLES=$(SAMPLES) eng3023/blender/build.sh "$(6)" "$(7)" "$(8)" "$(9)" "$(BLENDER_DIR)/$(5)-Blender.mp4"; \
	fi
	cp "$(BLENDER_DIR)/$(5)-Blender.mp4" "$$@"
	@if [ ! -f "$$(dir $$@)posters/$(3).jpg" ] && command -v $(FFMPEG) >/dev/null 2>&1; then \
	  $(FFMPEG) -y -ss 20 -i "$$@" -frames:v 1 -vf "scale=1280:-1" "$$(dir $$@)posters/$(3).jpg" >/dev/null 2>&1 \
	    || $(FFMPEG) -y -sseof -3 -i "$$@" -frames:v 1 -vf "scale=1280:-1" "$$(dir $$@)posters/$(3).jpg" >/dev/null 2>&1 || true; \
	fi
else
$(VIDEOS_DIR)/$(2)/$(3).mp4: eng3023/$(4).py eng3023/style.py eng3023/common.py
	@mkdir -p "$$(dir $$@)posters"
	@if [ -f "$(BLENDER_DIR)/$(3).mp4" ]; then \
	  echo "COPY    [Blender] $(BLENDER_DIR)/$(3).mp4 -> $$@"; \
	  cp "$(BLENDER_DIR)/$(3).mp4" "$$@"; \
	elif [ -f "$(BLENDER_DIR)/$(5)-Blender.mp4" ]; then \
	  echo "COPY    [Blender] $(BLENDER_DIR)/$(5)-Blender.mp4 -> $$@"; \
	  cp "$(BLENDER_DIR)/$(5)-Blender.mp4" "$$@"; \
	else \
	  if [ ! -f "media/videos/$(4)/$(QUALITY_DIR)/$(5).mp4" ] || [ "eng3023/$(4).py" -nt "media/videos/$(4)/$(QUALITY_DIR)/$(5).mp4" ]; then \
	    echo "RENDER  [Manim -q$(QUALITY)] eng3023/$(4).py :: $(5) (set BLENDER=1 for Cycles 3D)"; \
	    $(UV) run manim -q$(QUALITY) --format=mp4 "eng3023/$(4).py" "$(5)"; \
	  fi; \
	  cp "media/videos/$(4)/$(QUALITY_DIR)/$(5).mp4" "$$@"; \
	fi
	@if [ ! -f "$$(dir $$@)posters/$(3).jpg" ] && command -v $(FFMPEG) >/dev/null 2>&1; then \
	  $(FFMPEG) -y -ss 20 -i "$$@" -frames:v 1 -vf "scale=1280:-1" "$$(dir $$@)posters/$(3).jpg" >/dev/null 2>&1 \
	    || $(FFMPEG) -y -sseof -3 -i "$$@" -frames:v 1 -vf "scale=1280:-1" "$$(dir $$@)posters/$(3).jpg" >/dev/null 2>&1 || true; \
	fi
endif
endef

# --- Lecture 1: Introduction to EMC (6 videos) ---
$(eval $(call MANIM_VIDEO,lecture1,lecture1,L1-1-CommonImpedanceCoupling,l1_coupling,CommonImpedanceCoupling))
$(eval $(call MANIM_VIDEO,lecture1,lecture1,L1-2-ElectricFieldCoupling,l1_coupling,ElectricFieldCoupling))
$(eval $(call MANIM_VIDEO,lecture1,lecture1,L1-3-MagneticFieldCoupling,l1_coupling,MagneticFieldCoupling))
$(eval $(call MANIM_VIDEO,lecture1,lecture1,L1-4-RadiatedCoupling,l1_coupling,RadiatedCoupling))
$(eval $(call MANIM_VIDEO,lecture1,lecture1,L1-5-TrapezoidSpectrum,l1_spectrum,TrapezoidSpectrum))
$(eval $(call MANIM_VIDEO,lecture1,lecture1,L1-6-RiseTimeEffect,l1_spectrum,RiseTimeEffect))

# --- Lecture 2: Maxwell's equations, integral form (7 videos, 4 Blender) ---
$(eval $(call BLENDER_VIDEO,lecture2,part2,P2-07-FluxIntegral-Blender,l2_gauss,FluxIntegral,flux_integral.py,l2_overlays.py,FluxIntegralOverlay,30.1))
$(eval $(call MANIM_VIDEO,lecture2,part2,P2-08-GaussLaw,l2_gauss,GaussLaw))
$(eval $(call BLENDER_VIDEO,lecture2,part2,P2-09-LineChargeGauss-Blender,l2_gauss,LineChargeGauss,line_charge_gauss.py,l2_overlays.py,LineChargeGaussOverlay,28.6))
$(eval $(call MANIM_VIDEO,lecture2,part2,P2-10-GaussMagnetic,l2_gauss,GaussMagnetic))
$(eval $(call MANIM_VIDEO,lecture2,part2,P2-11-AmpereCirculation,l2_laws,AmpereCirculation))
$(eval $(call BLENDER_VIDEO,lecture2,part2,P2-12-FaradayLaw-Blender,l2_laws,FaradayLaw,faraday_law.py,l2_overlays.py,FaradayLawOverlay,30.4))
$(eval $(call BLENDER_VIDEO,lecture2,part2,P2-13-DisplacementCurrent-Blender,l2_laws,DisplacementCurrent,displacement_current.py,l2_overlays.py,DisplacementCurrentOverlay,27.7))

# --- Lecture 3: Maxwell's equations, differential form & phasors (6 videos) ---
$(eval $(call MANIM_VIDEO,lecture3,part2,P2-14-Divergence,l2_operators,Divergence))
$(eval $(call MANIM_VIDEO,lecture3,part2,P2-15-Curl,l2_operators,Curl))
$(eval $(call MANIM_VIDEO,lecture3,part2,P2-16-IntegralTheorems,l2_operators,IntegralTheorems))
$(eval $(call MANIM_VIDEO,lecture3,part2,P2-17-Phasors,l2_frequency,Phasors))
$(eval $(call MANIM_VIDEO,lecture3,part2,P2-18-ConductionDisplacement,l2_frequency,ConductionDisplacement))
$(eval $(call MANIM_VIDEO,lecture3,part2,P2-19-MaxwellCouplingMap,l2_frequency,MaxwellCouplingMap))

# --- Lecture 4: Plane waves in lossless media (5 videos, 3 Blender) ---
$(eval $(call BLENDER_VIDEO,lecture4,part3,P3-20-LeapfrogWave-Blender,l3_waves,LeapfrogWave,leapfrog_wave.py,l3_overlays.py,LeapfrogWaveOverlay,29.7))
$(eval $(call MANIM_VIDEO,lecture4,part3,P3-21-WaveEquationBeads,l3_waves,WaveEquationBeads))
$(eval $(call MANIM_VIDEO,lecture4,part3,P3-22-TravellingWave,l3_waves,TravellingWave))
$(eval $(call BLENDER_VIDEO,lecture4,part3,P3-23-IntrinsicImpedance-Blender,l3_waves,IntrinsicImpedance,intrinsic_impedance.py,l3_overlays.py,IntrinsicImpedanceOverlay,29.2))
$(eval $(call BLENDER_VIDEO,lecture4,part3,P3-24-PoyntingVector-Blender,l3_waves,PoyntingVector,poynting_vector.py,l3_overlays.py,PoyntingVectorOverlay,26.7))

# --- Lecture 5: Lossy media and skin depth (3 videos, 1 Blender) ---
$(eval $(call BLENDER_VIDEO,lecture5,part3,P3-25-PropagationSpiral-Blender,l3_lossy,PropagationSpiral,propagation_spiral.py,l3_overlays.py,PropagationSpiralOverlay,29.2))
$(eval $(call MANIM_VIDEO,lecture5,part3,P3-26-LossTangent,l3_lossy,LossTangent))
$(eval $(call MANIM_VIDEO,lecture5,part3,P3-27-SkinDepth,l3_lossy,SkinDepth))

# --- Lecture 6: Reflection and shielding (5 videos, 1 Blender) ---
$(eval $(call MANIM_VIDEO,lecture6,part3,P3-28-ReflectionBoundary,l3_shielding,ReflectionBoundary))
$(eval $(call MANIM_VIDEO,lecture6,part3,P3-29-ReflectionLoss,l3_shielding,ReflectionLoss))
$(eval $(call MANIM_VIDEO,lecture6,part3,P3-30-AbsorptionLoss,l3_shielding,AbsorptionLoss))
$(eval $(call MANIM_VIDEO,lecture6,part3,P3-31-ShieldingEffectiveness,l3_shielding,ShieldingEffectiveness))
$(eval $(call BLENDER_VIDEO,lecture6,part3,P3-32-SlotLeakage-Blender,l3_shielding,SlotLeakage,slot_leakage.py,l3_overlays.py,SlotLeakageOverlay,28.6))

# --- Lecture 7: Boundary value problems (8 videos) ---
$(eval $(call MANIM_VIDEO,lecture7,part4,P4-33-PillboxBoundary,l4_boundary,PillboxBoundary))
$(eval $(call MANIM_VIDEO,lecture7,part4,P4-34-FieldLineRefraction,l4_boundary,FieldLineRefraction))
$(eval $(call MANIM_VIDEO,lecture7,part4,P4-35-ConductorBoundary,l4_boundary,ConductorBoundary))
$(eval $(call MANIM_VIDEO,lecture7,part4,P4-36-LaplaceRelaxation,l4_boundary,LaplaceRelaxation))
$(eval $(call MANIM_VIDEO,lecture7,part4,P4-37-Uniqueness,l4_boundary,Uniqueness))
$(eval $(call MANIM_VIDEO,lecture7,part4,P4-38-MethodOfImages,l4_boundary,MethodOfImages))
$(eval $(call MANIM_VIDEO,lecture7,part4,P4-39-SeparationOfVariables,l4_boundary,SeparationOfVariables))
$(eval $(call MANIM_VIDEO,lecture7,part4,P4-40-PoissonCurvature,l4_boundary,PoissonCurvature))

# --- Tutorial 3: case study, EMC inside a quantum processor package (4 videos) ---
$(eval $(call MANIM_VIDEO,tutorial3,tutorial3,T3-1-BoxMode,t3_package,BoxMode))
$(eval $(call MANIM_VIDEO,tutorial3,tutorial3,T3-2-DifferentialPickup,t3_package,DifferentialPickup))
$(eval $(call MANIM_VIDEO,tutorial3,tutorial3,T3-3-CouplingMap,t3_package,CouplingMap))
$(eval $(call MANIM_VIDEO,tutorial3,tutorial3,T3-4-AvoidedCrossing,t3_package,AvoidedCrossing))

# --- Lecture 8: Smith chart and matching (9 videos) ---
$(eval $(call MANIM_VIDEO,lecture8,part5,P5-41-ReflectionOnLine,l5_smith,ReflectionOnLine))
$(eval $(call MANIM_VIDEO,lecture8,part5,P5-42-MobiusMap,l5_smith,MobiusMap))
$(eval $(call MANIM_VIDEO,lecture8,part5,P5-43-ReadingTheChart,l5_smith,ReadingTheChart))
$(eval $(call MANIM_VIDEO,lecture8,part5,P5-44-LineRotation,l5_smith,LineRotation))
$(eval $(call MANIM_VIDEO,lecture8,part5,P5-45-AdmittanceChart,l5_smith,AdmittanceChart))
$(eval $(call MANIM_VIDEO,lecture8,part5,P5-46-ElementMoves,l5_smith,ElementMoves))
$(eval $(call MANIM_VIDEO,lecture8,part5,P5-47-LNetworkMatch,l5_smith,LNetworkMatch))
$(eval $(call MANIM_VIDEO,lecture8,part5,P5-48-SingleStubMatch,l5_smith,SingleStubMatch))
$(eval $(call MANIM_VIDEO,lecture8,part5,P5-49-MatchBandwidth,l5_smith,MatchBandwidth))

# --- Tutorial 2: Smith chart (1 video) ---
$(eval $(call MANIM_VIDEO,tutorial2,part5,P5-50-TutorialMatch,l5_smith,TutorialMatch))

# --- Lecture 9: Antennas I, current to radiation (6 videos, 2 Blender) ---
$(eval $(call MANIM_VIDEO,lecture9,part6,P6-51-KinkRadiation,l6_antennas,KinkRadiation))
$(eval $(call MANIM_VIDEO,lecture9,part6,P6-52-RetardedPotential,l6_antennas,RetardedPotential))
$(eval $(call MANIM_VIDEO,lecture9,part6,P6-53-NearFarField,l6_antennas,NearFarField))
$(eval $(call MANIM_VIDEO,lecture9,part6,P6-54-DipoleFieldLines,l6_antennas,DipoleFieldLines))
$(eval $(call BLENDER_VIDEO,lecture9,part6,P6-55-RadiationPattern-Blender,l6_antennas,RadiationPattern,radiation_pattern.py,l6_overlays.py,RadiationPatternOverlay,28.3))
$(eval $(call BLENDER_VIDEO,lecture9,part6,P6-56-RadiatedPower-Blender,l6_antennas,RadiatedPower,radiated_power.py,l6_overlays.py,RadiatedPowerOverlay,29.0))

# --- Lecture 10: Antennas II, dipoles to cables (5 videos, 3 Blender) ---
$(eval $(call BLENDER_VIDEO,lecture10,part6,P6-57-HalfWaveDipole-Blender,l6_antennas,HalfWaveDipole,halfwave_dipole.py,l6_overlays.py,HalfWaveDipoleOverlay,26.7))
$(eval $(call MANIM_VIDEO,lecture10,part6,P6-58-Directivity,l6_antennas,Directivity))
$(eval $(call BLENDER_VIDEO,lecture10,part6,P6-59-TwoElementArray-Blender,l6_antennas,TwoElementArray,two_element_array.py,l6_overlays.py,TwoElementArrayOverlay,27.7))
$(eval $(call BLENDER_VIDEO,lecture10,part6,P6-60-CommonModeRadiation-Blender,l6_antennas,CommonModeRadiation,common_mode.py,l6_overlays.py,CommonModeOverlay,29.4))
$(eval $(call MANIM_VIDEO,lecture10,part6,P6-61-FriisLink,l6_antennas,FriisLink))

# --- Tutorial 4: case study, USB 3.0 noise in the Wi-Fi band (4 videos) ---
$(eval $(call BLENDER_VIDEO,tutorial4,tutorial4,T4-1-DataSpectrum-Blender,t4_usb_wifi,DataSpectrum,data_spectrum.py,t4_overlays.py,DataSpectrumOverlay,34.6))
$(eval $(call BLENDER_VIDEO,tutorial4,tutorial4,T4-2-NoiseFloor-Blender,t4_usb_wifi,NoiseFloor,noise_floor.py,t4_overlays.py,NoiseFloorOverlay,33.0))
$(eval $(call BLENDER_VIDEO,tutorial4,tutorial4,T4-3-ConnectorLeak-Blender,t4_usb_wifi,ConnectorLeak,connector_leak.py,t4_overlays.py,ConnectorLeakOverlay,33.5))
$(eval $(call BLENDER_VIDEO,tutorial4,tutorial4,T4-4-RangeLoss-Blender,t4_usb_wifi,RangeLoss,range_loss.py,t4_overlays.py,RangeLossOverlay,31.2))

# --- Tutorial 6: case study, satellites and radio astronomy (4 videos, Blender only) ---
$(eval $(call BLENDER_ONLY_VIDEO,tutorial6,tutorial6,T6-1-SatelliteCable-Blender,satellite_cable.py,t6_overlays.py,SatelliteCableOverlay,24.6))
$(eval $(call BLENDER_ONLY_VIDEO,tutorial6,tutorial6,T6-2-ConstellationSum-Blender,constellation_sum.py,t6_overlays.py,ConstellationSumOverlay,25.6))
$(eval $(call BLENDER_ONLY_VIDEO,tutorial6,tutorial6,T6-3-BeamCrossing-Blender,beam_crossing.py,t6_overlays.py,BeamCrossingOverlay,27.6))
$(eval $(call BLENDER_ONLY_VIDEO,tutorial6,tutorial6,T6-4-DataLoss-Blender,data_loss.py,t6_overlays.py,DataLossOverlay,29.8))

# ---------------------------------------------------------------------------
# TikZ figures and printable A4 handouts
# ---------------------------------------------------------------------------

$(FIGURES_DIR)/%.svg: slides/figures/%.tex slides/figures/emc-style.tex
	@mkdir -p "$(dir $@)" "slides/figures/build/$(dir $*)"
	@TEXINPUTS=".:$(CURDIR)/slides/figures:" $(PDFLATEX) -interaction=nonstopmode -halt-on-error \
	  -output-directory "slides/figures/build/$(dir $*)" "$<" > "slides/figures/build/$*.out" 2>&1 \
	  || { echo "FAILED: $< (see slides/figures/build/$*.out)"; tail -20 "slides/figures/build/$*.out"; exit 1; }
	@if command -v $(PDF2SVG) >/dev/null 2>&1; then \
	  $(PDF2SVG) "slides/figures/build/$*.pdf" "$@"; \
	elif command -v pdftocairo >/dev/null 2>&1; then \
	  pdftocairo -svg "slides/figures/build/$*.pdf" "$@"; \
	elif command -v dvisvgm >/dev/null 2>&1; then \
	  dvisvgm --pdf --no-fonts -q -o "$@" "slides/figures/build/$*.pdf"; \
	else \
	  echo "ERROR: install pdf2svg, pdftocairo (poppler), or dvisvgm to convert PDF -> SVG" >&2; exit 1; \
	fi
	@echo "BUILT   $@"

HANDOUT_TEX := $(wildcard slides/figures/handouts/*.tex)
HANDOUT_PDF := $(patsubst slides/figures/handouts/%.tex,$(HANDOUTS_DIR)/%.pdf,$(HANDOUT_TEX))

# The University's typeface and colours come from handouts/ (uog-sheet.sty, uog-brand.sty, fonts/), so LuaLaTeX runs there.
$(HANDOUTS_DIR)/%.pdf: slides/figures/handouts/%.tex handouts/uog-sheet.sty handouts/uog-brand.sty
	@mkdir -p "$(HANDOUTS_DIR)" "slides/figures/build/handouts"
	@(cd handouts && $(LUALATEX) -interaction=nonstopmode -halt-on-error \
	  -output-directory "../slides/figures/build/handouts" "../$<") > "slides/figures/build/handouts/$*.txt" 2>&1 \
	  || { echo "FAILED: $< (see slides/figures/build/handouts/$*.txt)"; tail -20 "slides/figures/build/handouts/$*.txt"; exit 1; }
	cp "slides/figures/build/handouts/$*.pdf" "$@"
	@echo "BUILT   $@"

$(NODE_LOCK): slides/package.json slides/package-lock.json
	cd slides && $(NPM) install

# ---------------------------------------------------------------------------
# Per-deck targets: <deck>, videos-<deck>, figures-<deck>, slides-<deck>,
#                   dev-<deck>, pdf-<deck>  (plus short aliases l1..l10, t1..t6)
# ---------------------------------------------------------------------------

define DECK_RULES
FIGURES_TEX_$(1) := $(wildcard slides/figures/$(1)/*.tex)
FIGURES_$(1)     := $$(patsubst slides/figures/%.tex,$(FIGURES_DIR)/%.svg,$$(FIGURES_TEX_$(1)))
ALL_FIGURES      += $$(FIGURES_$(1))

.PHONY: $(1) $(ALIAS_$(1)) videos-$(1) videos-$(ALIAS_$(1)) \
        figures-$(1) figures-$(ALIAS_$(1)) slides-$(1) slides-$(ALIAS_$(1)) \
        dev-$(1) dev-$(ALIAS_$(1)) pdf-$(1) pdf-$(ALIAS_$(1)) \
        check-contrast-$(1) check-contrast-$(ALIAS_$(1))

# Full lecture build: render videos, build figures, compile Slidev deck.
$(1): videos-$(1) figures-$(1) $(DIST_DIR)/$(1)/index.html
	@stale=0; \
	for v in $$(VIDEOS_$(1)); do \
	  if [ -f "$$$$v" ] && [ "$$$$v" -nt "$(DIST_DIR)/$(1)/index.html" ]; then stale=1; break; fi; \
	done; \
	if [ "$$$$stale" = "1" ]; then \
	  echo "REBUILD $(DIST_DIR)/$(1) (videos updated)"; \
	  cd slides && $(NPM) run build:$(ALIAS_$(1)); \
	fi
	@echo "READY   $(1) -> $(DIST_DIR)/$(1)/index.html"

$(ALIAS_$(1)): $(1)

videos-$(1): $$(VIDEOS_$(1))
	@echo "VIDEOS  $(1) up to date ($$(words $$(VIDEOS_$(1))) clip(s))."
videos-$(ALIAS_$(1)): videos-$(1)

figures-$(1): $$(FIGURES_$(1))
	@echo "FIGURES $(1) up to date ($$(words $$(FIGURES_$(1))) figure(s))."
figures-$(ALIAS_$(1)): figures-$(1)

$(DIST_DIR)/$(1)/index.html: slides/$(1).md slides/style.css $$(FIGURES_$(1)) | $(NODE_LOCK)
	cd slides && $(NPM) run build:$(ALIAS_$(1))

slides-$(1): figures-$(1) $(DIST_DIR)/$(1)/index.html
slides-$(ALIAS_$(1)): slides-$(1)

dev-$(1): figures-$(1) | $(NODE_LOCK)
	cd slides && $(NPM) run dev:$(ALIAS_$(1))
dev-$(ALIAS_$(1)): dev-$(1)

slides/$(1).pdf: slides/$(1).md slides/style.css $$(FIGURES_$(1)) | $(NODE_LOCK)
	PATH="$(CURDIR)/.venv/bin:$$$$PATH" sh slides/scripts/export-accessible-pdf.sh $(1)

pdf-$(1): slides/$(1).pdf
pdf-$(ALIAS_$(1)): pdf-$(1)

check-contrast-$(1): slides-$(1)
	bash slides/scripts/run-contrast.sh $(1)
check-contrast-$(ALIAS_$(1)): check-contrast-$(1)
endef

$(foreach d,$(DECKS),$(eval $(call DECK_RULES,$(d))))

# ---------------------------------------------------------------------------
# Course-wide targets
# ---------------------------------------------------------------------------

.PHONY: help list setup videos figures handouts captions site pdfs moodle all \
        check-contrast magnetostatics-figures clean clean-videos

setup: ## Install Python (uv) and Slidev (npm) dependencies
	$(UV) sync --extra slides
	cd slides && $(NPM) install

videos: $(ALL_VIDEOS) ## Render and install all 61 ENG3023 videos
	@echo "All $(words $(ALL_VIDEOS)) ENG3023 videos are up to date."

figures: $(ALL_FIGURES) ## Build all TikZ figures for ENG3023 slides
	@echo "All $(words $(ALL_FIGURES)) slide figures are up to date."

handouts: $(HANDOUT_PDF) ## Build printable A4 student handouts (formula sheet, Smith chart)
	@echo "Handouts up to date in $(HANDOUTS_DIR)/."

captions: ## Regenerate WebVTT captions and video-transcripts.html
	$(UV) run python slides/scripts/extract-captions.py

site: figures handouts | $(NODE_LOCK) ## Build full student portal (10 lectures, 6 tutorials + landing page + handouts)
	cd slides && $(NPM) run build:site

pdfs: $(addprefix pdf-,$(DECKS)) ## Export tagged accessible Moodle PDFs for all 17 decks

# The covers have the University logo only if its file is there (it is not in git, see slides/README.md).
moodle: export VITE_UOG_LOGO := $(if $(wildcard slides/public/assets/UoG_logo_boxed.svg),1,0)
moodle: $(addprefix pdf-,$(filter-out revision%,$(DECKS))) ## Pack slides, PDFs, handouts, videos and notebooks as Moodle course backups
	@if [ -z "$$(find $(VIDEOS_DIR) -name '*.mp4' | head -1)" ]; then \
	  echo "VIDEOS  from the branch course-videos"; \
	  git fetch origin course-videos && git archive FETCH_HEAD videos | tar -x -C slides/public; \
	fi
	PATH="$(CURDIR)/.venv/bin:$$PATH" sh notebooks/build.sh
	sh handouts/build.sh
	python3 slides/scripts/build-moodle-course.py

check-contrast: $(addprefix check-contrast-,$(DECKS)) ## Run WCAG 2.1 AA contrast audit on all 17 decks

all: videos figures handouts captions site ## Build everything: all 61 videos, figures, handouts, captions, and portal

magnetostatics-figures: ## Build standalone magnetostatics TikZ diagrams in figures/
	sh figures/build.sh

clean: ## Remove built slide decks and LaTeX scratch files (keeps rendered videos)
	rm -rf $(DIST_DIR) slides/figures/build slides/lecture*.pdf slides/tutorial*.pdf

clean-videos: ## Remove rendered Manim/Blender media/ and copied slide MP4s
	rm -rf media $(ALL_VIDEOS)

list: ## Show every deck with its alias, video count, and figure count
	@printf "%-12s %-6s %7s %8s\n" "Deck" "Alias" "Videos" "Figures"
	@printf "%-12s %-6s %7s %8s\n" "----" "-----" "------" "-------"
	@$(foreach d,$(DECKS),printf "%-12s %-6s %7d %8d\n" "$(d)" "$(ALIAS_$(d))" "$(words $(VIDEOS_$(d)))" "$(words $(FIGURES_$(d)))";)

help: ## Show this help
	@echo "ENG3023 build targets"
	@echo ""
	@echo "Per-lecture workflow (replace lecture1/l1 with lecture1..lecture10, tutorial1..tutorial6 or l1..l10, t1..t6):"
	@echo "  make lecture1              Render videos + build figures + compile Lecture 1 slides"
	@echo "  make l1 QUALITY=l          Fast 480p preview build of Lecture 1"
	@echo "  make l2 BLENDER=1          Render 3D scenes with Cycles/Blender instead of Manim"
	@echo "  make videos-l1             Render and install only Lecture 1's videos"
	@echo "  make figures-l1            Build only Lecture 1's TikZ figures"
	@echo "  make slides-l1             Build Lecture 1's figures + Slidev deck (no video renders)"
	@echo "  make dev-l1                Present Lecture 1 live (http://localhost:3030)"
	@echo "  make pdf-l1                Export tagged accessible Moodle PDF (slides/lecture1.pdf)"
	@echo "  make check-contrast-l1     Run WCAG 2.1 AA contrast audit on Lecture 1"
	@echo ""
	@echo "Course-wide targets:"
	@echo "  make setup                 Install Python (uv --extra slides) and Node (npm) deps"
	@echo "  make list                  List all 17 decks with aliases and asset counts"
	@echo "  make videos                Render and install all 61 ENG3023 videos"
	@echo "  make figures               Build all TikZ slide figures"
	@echo "  make handouts              Compile printable A4 handouts (formula sheet, Smith chart)"
	@echo "  make captions              Regenerate WebVTT captions and video-transcripts.html"
	@echo "  make site                  Build full student portal (10 lectures, 6 tutorials + landing page)"
	@echo "  make pdfs                  Export tagged accessible PDFs for all 17 decks"
	@echo "  make moodle                Pack the course as Moodle backups in slides/dist/moodle/"
	@echo "  make check-contrast        Run WCAG 2.1 AA contrast audit across all 17 decks"
	@echo "  make all                   Build all videos, figures, handouts, captions, and portal"
	@echo "  make clean                 Remove built slides/dist, PDFs, and LaTeX scratch files"
	@echo "  make clean-videos          Remove rendered media/ and copied slide MP4s"
	@echo ""
	@echo "Options:"
	@echo "  QUALITY=l|m|h|k            Manim quality: 480p15, 720p30, 1080p60 (default), 4K60"
	@echo "  BLENDER=0|1                0 (default: reuse existing Blender MP4s or Manim); 1 (render Cycles 3D)"
	@echo "  SAMPLES=16                 Cycles samples when BLENDER=1"
