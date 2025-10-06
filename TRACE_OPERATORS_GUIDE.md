# Simple Trace Operators - Usage Guide

The new simple trace operators work differently from the complex stateful ones:

## How to Use:

### For Trace Vertex:
1. Create a sketch first (using any of the sketch creation methods)
2. **Important**: Click on the mesh object you want to trace from (not the sketch)
3. Switch to **Edit mode** (Tab key) 
4. Select the vertices you want to trace
5. Click "Trace Vertex" button in the CAD Sketcher tools panel
6. The selected vertices will be added as 2D points in the active sketch

### For Trace Edge:
1. Create a sketch first (using any of the sketch creation methods)
2. **Important**: Click on the mesh object you want to trace from (not the sketch)
3. Switch to **Edit mode** (Tab key)
4. Select the edges you want to trace
5. Click "Trace Edge" button in the CAD Sketcher tools panel
6. The selected edges will be added as 2D lines (with endpoints) in the active sketch

## Key Differences from Complex Operators:

- **No hover interaction** - eliminates the mesh element detection crash
- **Works with Blender's standard selection system** - uses Edit mode selection
- **Batch processing** - can trace multiple vertices/edges at once
- **Simple workflow** - no stateful multi-step process
- **Direct execution** - immediate results, no preview states
- **Works with any mesh object** - automatically finds the mesh with selected elements

## Error Prevention:

- The operators check that you're in Edit mode with geometry selected
- They verify an active sketch exists before proceeding
- They transform coordinates properly from world space to sketch plane
- They use bounds checking and error handling for robustness

## Benefits:

- No more hover-triggered crashes
- Familiar Blender workflow (Edit mode selection)
- Better performance for multiple elements
- Clear error messages for improper usage
- Works with any mesh geometry in the scene