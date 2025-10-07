# Parametric Trace System - Complete Guide

The CAD Sketcher now features a powerful **Parametric Trace System** that creates live links between sketch entities and source mesh geometry. When you modify the original mesh, traced entities automatically update to maintain design intent!

## ✨ Key Features

### 🎨 **Visual Distinction**
- **Light blue coloring** for all traced entities (customizable in theme settings)
- **Linked icon** in the entities list panel
- **Source information** showing which object and element index

### 🔗 **Parametric Linking** 
- Traced entities stay synchronized with source geometry
- Automatic updates when mesh changes (via Blender's depsgraph system)
- Maintains precise coordinate transformation to sketch plane

### 📊 **Full Traceability**
- Each traced entity stores its source object name and element index
- UI shows exactly which mesh element each sketch entity comes from
- Visual feedback helps track design relationships

## 🚀 How to Use

### **Trace Vertices (Creates Parametric Points)**
1. Create a sketch first (using any sketch creation method)
2. **Important**: Click on the mesh object you want to trace from (not the sketch)
3. Switch to **Edit mode** (Tab key) 
4. Select the vertices you want to trace
5. Click "Trace Vertex" button in CAD Sketcher tools panel
6. ✨ **Light blue points** appear in your sketch, parametrically linked to the original vertices!

### **Trace Edges (Creates Parametric Lines)**  
1. Create a sketch first (using any sketch creation method)
2. **Important**: Click on the mesh object you want to trace from (not the sketch)
3. Switch to **Edit mode** (Tab key)
4. Select the edges you want to trace
5. Click "Trace Edge" button in CAD Sketcher tools panel
6. ✨ **Light blue lines** appear in your sketch, parametrically linked to the original edges!

## 🎯 Parametric Behavior

### **What Gets Updated Automatically:**
- **Point positions** when source vertices move
- **Line endpoints** when source edge vertices move  
- **Coordinate transformations** maintained correctly to sketch plane
- **Real-time sync** via Blender's scene update system

### **When Updates Happen:**
- Mesh editing (moving vertices, extruding, etc.)
- Object transformations (moving, rotating, scaling the mesh)
- Any operation that triggers Blender's depsgraph update
- **Automatic and seamless** - no manual refresh needed!

### **Design Intent Preservation:**
- Traced points follow their source vertices precisely
- Traced lines maintain connection to original edges
- Sketch plane coordinate system respected
- Perfect for adaptive/responsive designs

## 🎨 Visual System

### **Entity Colors:**
- **Default entities**: Standard colors (black/gray)
- **Traced entities**: Light blue (`0.4, 0.8, 1.0, 0.8`)
- **Selected traced**: Light blue with selection highlight
- **Customizable** in CAD Sketcher theme settings

### **UI Indicators:**
- **🔗 Linked icon** next to traced entities in list
- **Source info** showing `"Traced from: ObjectName[ElementIndex]"`
- **Immediate recognition** of parametric vs. static geometry

## 💡 Advanced Workflow Examples

### **Adaptive Bracket Design:**
1. Model base geometry as mesh
2. Create sketch on mounting face
3. Trace key mounting hole positions
4. Design bracket features using traced points as references
5. ✨ **Modify original mesh** → bracket automatically adapts!

### **Responsive Panel Layouts:**
1. Create main panel as mesh object
2. Create sketches on panel faces  
3. Trace panel edges and corners
4. Design sub-components using traced geometry
5. ✨ **Resize main panel** → all components update proportionally!

### **Precision Assembly References:**
1. Import existing CAD geometry as mesh
2. Create new sketches for additional features
3. Trace critical reference points/edges from imported geometry
4. ✨ **Update imported model** → new features stay precisely aligned!

## 🔧 Technical Details

### **Data Storage:**
- `traced: BoolProperty` - Marks entity as parametrically linked
- `trace_source_object: StringProperty` - Source mesh object name
- `trace_source_element: IntProperty` - Vertex/edge index in source mesh

### **Update System:**
- Uses `depsgraph_update_post` handler for automatic updates
- Validates source objects and element indices
- Handles coordinate transformation with floating-point tolerance
- Robust error handling for deleted/invalid sources

### **Performance:**
- Only updates when source geometry actually changes
- Efficient coordinate transformation using matrix math
- Minimal overhead - only active when traced entities exist
- Batched updates for multiple traced entities

## 🛠️ Advantages Over Manual Methods

### **Compared to Manual Copying:**
- ✅ **Automatic updates** vs. manual re-positioning
- ✅ **Perfect precision** vs. approximation
- ✅ **Design intent preservation** vs. static snapshots
- ✅ **Visual feedback** vs. guessing relationships

### **Compared to Complex Constraints:**
- ✅ **Simple workflow** vs. constraint setup complexity  
- ✅ **Direct relationship** vs. indirect constraint chains
- ✅ **Reliable updates** vs. constraint solving issues
- ✅ **Performance** vs. constraint system overhead

### **True Parametric CAD Behavior:**
- ✅ **Live geometry links** like professional CAD systems
- ✅ **Adaptive designs** that respond to changes
- ✅ **Traceable relationships** for design documentation
- ✅ **Blender integration** with familiar workflows

## 🎊 The Result

**You now have TRUE PARAMETRIC TRACING in Blender!** 

Your traced sketch entities are no longer static copies - they're **living links** to the original geometry. Change the original mesh and watch your sketches update automatically. This brings professional CAD-style parametric behavior directly into Blender's environment!

Perfect for adaptive designs, precision assemblies, and maintaining design relationships across complex models. 🚀