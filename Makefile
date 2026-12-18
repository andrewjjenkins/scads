# Each object NAME lives in NAME/NAME.py and must write out/NAME.scad.
# To add a new object, create NAME/NAME.py and add NAME to OBJECTS.
OBJECTS := stand carina-frame

OUT      := out
SCADS    := $(OBJECTS:%=$(OUT)/%.scad)
STLS     := $(OBJECTS:%=$(OUT)/%.stl)

.PHONY: all scad stl clean $(OBJECTS) $(OBJECTS:%=dev-%)

all: stl

scad: $(SCADS)
stl: $(STLS)

# `make stand` builds just one object's STL
$(OBJECTS): %: $(OUT)/%.stl

# `make dev-stand`: rebuild out/stand.scad on every change to stand/*.py and
# open it in openscad (which auto-reloads). See tools/dev.py.
$(OBJECTS:%=dev-%): dev-%:
	@python3 tools/dev.py $*

# Keep the intermediate .scad files around
.SECONDARY: $(SCADS)

# Secondary expansion lets the stem appear twice: NAME/NAME.py
.SECONDEXPANSION:
$(OUT)/%.scad: $$*/$$*.py
	mkdir -p $(OUT)
	python $<

$(OUT)/%.stl: $(OUT)/%.scad
	openscad -o $@ --export-format binstl $<

clean:
	rm -rf $(OUT)/
