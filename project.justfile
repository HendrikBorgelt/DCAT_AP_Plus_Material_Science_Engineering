## Add your own just recipes here. This is imported by the main justfile.

# Overriding recipes from the root justfile by adding a recipe with the same
# name in this file is not possible until a known issue in just is fixed,
# https://github.com/casey/just/issues/2540

# The hand-written part of each page, above the marker comment, stays as it is.
# Regenerate the reference part of the module pages (docs/modules/*.md)
[group('model development')]
gen-module-docs:
  uv run python scripts/gen_module_docs.py
