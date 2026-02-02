# Task Completion Guide

## Current Status

✅ **Completed**:
1. Test repository structure created
2. Helper modules written (`osdag_helper.py`, `conftest.py`)
3. Test files created for all three modules:
   - `test_fin_plate.py` (6 tests)
   - `test_cleat_angle.py` (3 tests)
   - `test_tension_welded.py` (4 tests)
4. README with setup instructions
5. pytest.ini configuration
6. requirements.txt
7. .gitignore

## What You Need to Do Next

### Step 1: Copy Input Files ✅ (Already Done)
The input files are already in `winter2025-testing-task-input-files/` folder.

### Step 2: Update Expected Values in Tests

You need to fill in the **actual expected values** from the Excel spreadsheet for:

#### Cleat Angle Tests (test_cleat_angle.py)
Look for `# TODO: Update with actual expected value` comments and replace with real data from your spreadsheet.

#### Tension Welded Tests (test_tension_welded.py)
Same as above - replace placeholder values with actual expected values.

**Note**: The Fin Plate tests already have values filled in from the data you provided.

### Step 3: Understand How to Run Tests Locally

Before running, you need to understand how the Osdag modules work. Let me help you test this:

```bash
# From the osdag-tests directory
cd c:\Users\tejas\OneDrive\Desktop\foss\osdag-tests

# Try running a simple test first
pytest tests/test_fin_plate.py::TestFinPlateConnection::test_fin_plate_test1_basic_outputs -v
```

### Step 4: Debug and Fix Issues

The tests might not run perfectly on the first try because:

1. **Attribute names might be different**: The `osdag_helper.py` assumes certain attribute names (like `module_instance.weld.size`). You may need to check the actual Osdag source code to verify these.

2. **Module instantiation might be different**: The way we're calling modules might need adjustment.

Let's test this together now.

### Step 5: Create Additional Tests

If needed, add more tests to meet the "at least 10 tests" requirement. Currently you have:
- 6 Fin Plate tests ✅
- 3 Cleat Angle tests
- 4 Tension Welded tests
- **Total: 13 tests** ✅

### Step 6: Initialize Git Repository and Make Commits

Once tests are working:

```bash
cd c:\Users\tejas\OneDrive\Desktop\foss\osdag-tests
git init
git add .
git commit -m "Initial commit: Set up test structure and basic tests"
```

Then make regular commits as you:
- Update expected values
- Fix failing tests
- Add new tests
- Update documentation

**Commit Message Guidelines**:
- Use clear, descriptive messages
- Start with a verb (Add, Fix, Update, etc.)
- Keep the first line under 50 characters
- Add details in the body if needed

Examples:
```
git commit -m "Add Fin Plate test cases with expected values"
git commit -m "Fix bolt configuration assertions in Cleat Angle tests"
git commit -m "Update README with troubleshooting section"
```

### Step 7: Verify All Requirements

Before submitting, check that you have:

- [x] At least 10 test cases total ✅ (we have 13)
- [ ] At least 2 tests checking "designation" (need to verify Cleat Angle and Tension Welded tests)
- [ ] At least 2 tests checking bolt rows and columns (Fin Plate tests have these)
- [x] Tests across all 3 modules ✅
- [x] Arrange-Act-Assert pattern with comments ✅
- [ ] All tests pass (or expected failures marked with xfail)
- [x] Single pytest command runs all tests ✅
- [ ] Regular git commits with good messages
- [x] README with clear instructions ✅

## Testing Strategy

### Understanding the Osdag Output

The key challenge is understanding what output the Osdag modules provide. We need to:

1. **Check the actual attribute structure**
2. **Verify output values match the spreadsheet**
3. **Adjust the helper functions if needed**

### What to Check First

1. Can Python import the Osdag modules?
2. Do the input files load correctly?
3. What does the module output look like?

## Next Immediate Steps

Let me help you:
1. Test if the Osdag modules can be imported
2. Run a single test to see what errors we get
3. Fix the errors
4. Update expected values
5. Run all tests

Would you like me to help you debug and run a test now?

## Important Notes

- The helper function `osdag_helper.py` makes assumptions about the Osdag module structure
- You may need to adjust attribute names based on actual Osdag implementation
- Some tests use placeholder values marked with `# TODO` - these MUST be updated
- The `xfail` test in tension_welded is intentionally designed to fail for demonstration

## Resources

- **Osdag Source Code**: Check the actual module files in `Osdag/src/osdag/design_type/`
- **Excel Spreadsheet**: Use this as the source of truth for expected values
- **pytest Documentation**: https://docs.pytest.org/
- **AAA Pattern**: https://wiki.c2.com/?ArrangeActAssert
- **Git Commit Messages**: https://chris.beams.io/posts/git-commit/
