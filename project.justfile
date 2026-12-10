## Add your own just recipes here. This is imported by the main justfile.

# Overriding recipes from the root justfile by adding a recipe with the same
# name in this file is not possible until a known issue in just is fixed,
# https://github.com/casey/just/issues/2540

# The hand-written part of each page, above the marker comment, stays as it is.
# Regenerate the reference part of the module pages (docs/modules/*.md)
[group('model development')]
gen-module-docs:
  uv run python scripts/gen_module_docs.py

# Regenerate the class data of the training workspace (docs/training/schema/dp_mse.json)
# and check the exercises in docs/training/patterns/ (exit 1 on problems)
[group('model development')]
gen-trainer-schema:
  uv run python scripts/gen_trainer_schema.py

# Rebuild the training workspace from trainer/ into docs/training/app/ (needs Node.js).
# The built files are committed, so the docs build itself needs no Node.js.
[group('model development')]
build-trainer:
  cd trainer && npm ci && npm run build
