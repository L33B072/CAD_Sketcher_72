[![CAD Sketcher](/resources/logos/wide_dark.png)](https://hlorus.github.io/CAD_Sketcher/#gh-light-mode-only)
[![CAD Sketcher](/resources/logos/wide_light.png)](https://hlorus.github.io/CAD_Sketcher/#gh-dark-mode-only)

#
<a href="https://discord.gg/GzpJsShgxa"><img alt="Discord" src="https://img.shields.io/discord/882152824249667594"></a>
![GitHub issues by-label](<https://img.shields.io/github/issues/hlorus/CAD_Sketcher/feature request>)
![GitHub issues by-label](https://img.shields.io/github/issues/hlorus/CAD_Sketcher/bug)

Constraint-based sketcher extension for [Blender](https://www.blender.org/) that allows to create precise 2d shapes by defining a set of geometric constraints like tangent, distance, angle, equal and more. Sketches stay editable and support a fully non-destructive workflow.

> :warning: **Experimental extension:** This is still work in progress, don't use it on production files without a backup.

Minimum version: Blender 4.2

## ✨ Latest Enhancements

### 🚀 **Streamlined Sketch Creation Workflow**
- **Enhanced "Add Sketch" Button**: Now integrates workplane selection directly into the sketch creation process
- **Sketch from Face**: Create sketches directly on existing geometry faces with one click
- **Standard Plane Creation**: Quick sketch creation on XY, XZ, YZ planes without visible workplanes
- **Clean UI**: Eliminates workplane visual clutter while maintaining full functionality

### 🔗 **Parametric Trace System** 
Revolutionary feature that creates **live links** between sketch entities and source mesh geometry:

- **🎨 Visual Distinction**: Traced entities appear in light blue with linked indicators
- **⚡ Real-time Updates**: Modify original mesh → traced sketch entities automatically follow
- **📊 Full Traceability**: UI shows exactly which mesh element each sketch entity comes from
- **🎯 Design Intent Preservation**: Perfect for adaptive designs and precision assemblies

**Workflow:**
1. Create sketch → Select source mesh → Edit mode → Select vertices/edges
2. Click "Trace Vertex/Edge" → Creates parametrically linked sketch entities
3. Modify original geometry → Sketch updates automatically! 

### 🔧 **Overlapping Geometry Fix**
Solved the long-standing issue where overlapping shapes created holes instead of proper geometry:

- **Smart Region Detection**: Automatically identifies all enclosed regions in overlapping shapes
- **Individual Face Creation**: Each enclosed area becomes a separate face (e.g., two overlapping rectangles = 3 faces: 2 L-shapes + 1 overlap rectangle)
- **No Shape Distortion**: Preserves original geometry while fixing overlap topology
- **User Control**: "Create Separate Faces" option in sketch properties

### 🛠️ **Enhanced Reliability**
- **Robust Error Handling**: Fixed hover-triggered crashes in geometry selection
- **Improved Mesh Processing**: Better vertex handling and face normal calculation
- **Bounds Checking**: Prevents IndexError crashes when picking geometry elements
- **Standard Blender Integration**: Uses familiar Edit mode selection workflows

### 📈 **Professional CAD Features**
These improvements bring CAD Sketcher closer to professional CAD software behavior:
- ✅ **Parametric Design**: Live geometry relationships
- ✅ **Adaptive Workflows**: Designs that respond to changes
- ✅ **Clean Topology**: Proper face separation for overlapping geometry
- ✅ **Precision Tools**: Accurate geometry tracing and positioning
- ✅ **Design Documentation**: Traceable relationships between components

## More than just an extension learn more: [CADsketcher.com](http://cadsketcher.com/)

## Links:

 - [Preferred Download Method](https://gumroad.com/a/891069555) (This way we can update you about big updates and ask your opinion on big changes)
 - [Easy To Read Roadmap](https://www.cadsketcher.com/cad-sketcher-roadmap)
 - [Github Roadmap](https://github.com/users/hlorus/projects/1)
 - [Documentation](https://hlorus.github.io/CAD_Sketcher/)
 - [Installation](https://hlorus.github.io/CAD_Sketcher/installation)
 - [Discord](https://discord.gg/EyRjypztmf)
 - [Report A Bug](https://github.com/hlorus/CAD_Sketcher/discussions/107)
 - [Feature Request](https://github.com/hlorus/CAD_Sketcher/discussions/106)
 - [Contribute](https://hlorus.github.io/CAD_Sketcher/advanced/#contribute)

### 📚 **Enhanced Documentation**

New comprehensive guides for the latest features:
- **[TRACE_OPERATORS_GUIDE.md](TRACE_OPERATORS_GUIDE.md)** - Complete parametric trace system documentation
- **[OVERLAPPING_SHAPES_FIX.md](OVERLAPPING_SHAPES_FIX.md)** - Technical details on overlapping geometry improvements  
- **[WORKPLANE_ENHANCEMENT_README.md](WORKPLANE_ENHANCEMENT_README.md)** - Streamlined sketch creation workflows


## Extension installation

- [Gumroad](https://gumroad.com/a/891069555) Download (This way we can update you about big updates and ask your opinion on big changes)
- Download the [ZIP archive](https://github.com/hlorus/CAD-Sketcher/archive/refs/heads/main.zip) (do not unpack it after downloading)
 <br><b>:warning:Mac users be careful your OS can auto-unpack extension's which will make them break!</b>
- Open Blender and go to: Edit > Preferences > Get Extensions > Extension Settings (Arrow in the top right corner) > Press "Install from Disk..." button
- Browse to the location of the ZIP and select it, then press "Install from Disk"


## Usage
Follow the [getting started](https://hlorus.github.io/CAD_Sketcher/getting_started) guide to get familiar with the extension.

### 🎯 **New Workflow Examples**

#### **Quick Sketch Creation:**
```
Method 1: Standard Planes
├── Click "XY Plane", "XZ Plane", or "YZ Plane" buttons
└── Sketch created instantly on standard plane

Method 2: From Existing Geometry  
├── Select mesh object → Click "Sketch from Face"
├── Pick any face on the mesh
└── Sketch created on selected face plane
```

#### **Parametric Design Workflow:**
```
Step 1: Create base geometry (mesh object)
Step 2: Create sketch on desired face
Step 3: Trace key reference points/edges from original mesh
Step 4: Design additional features using traced references
Step 5: Modify original mesh → Everything updates automatically! 🚀
```

#### **Overlapping Shapes (Fixed!):**
```
Before: Rectangle A + Rectangle B = Connected shapes with holes
After:  Rectangle A + Rectangle B = 3 separate faces (2 L-shapes + overlap)
Enable: Sketch Properties → "Create Separate Faces" ✅
```

## Donations :heart:
The project accepts donations through Open Collective.

<p>
<a href="https://opencollective.com/cadsketcher/contribute">
<img src="https://user-images.githubusercontent.com/64740362/182779318-b17ce498-f872-4a60-94c5-50391ec1e119.svg" width="300">
</a>
</p>

Alternatively individual developers can link their donation links here:

<a href="https://www.paypal.com/donate/?business=4A9SCSHAU3ZP6&no_recurring=0&currency_code=CHF">
hlorus - Lead Dev
</a>
