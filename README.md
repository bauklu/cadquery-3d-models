#  CadQuery 3D Models for AI Image-to-CAD Training

##  Overview
    This project contains a set of 3D CAD models created with **CadQuery** as part of a test assignment.  
    The objective was to generate diverse geometric shapes to serve as training data for an **AI image-to-CAD foundation model**

##  Implemented Models
    Each model was created as a separate Python script and exported both as `.stl` (for 3D use) and `.png` (for visualization)

    | # | Model | Description |
    |---|--------|-------------|
    | 01 | `basic_rounded_box` | Box with rounded edges |
    | 02 | `pyramid_with_flat_top` | Lofted pyramid with a flat top |
    | 03 | `box_with_holes` | Box with holes on top and side faces |
    | 04 | `gear` | Cylindrical gear-like shape with center and side holes |
    | 05 | `tray` | Rectangular open box without a bottom |

##  Technologies Used
    - **Python 3.11**
    - **CadQuery**
    - **CQ-Editor**
    - **STL export / 3D visualization**

##  Project Structure

    test_cadquery/
    ├── scripts/
    │ ├── 01_basic_rounded_box.py
    │ ├── 02_pyramid_with_flat_top.py
    │ ├── 03_box_with_holes.py
    │ ├── 04_gear.py
    │ └── 05_tray.py
    ├── screenshots/
    │ ├── 01_basic_rounded_box.png
    │ ├── 02_pyramid_with_flat_top.png
    │ ├── 03_box_with_holes.png
    │ ├── 04_gear.png
    │ └── 05_tray.png
    └── stl/
    ├── 01_basic_rounded_box.stl
    ├── 02_pyramid_with_flat_top.stl
    ├── 03_box_with_holes.stl
    ├── 04_gear.stl
    └── 05_tray.stl

##  Example

    Example of generating a simple rounded box:

    ```python```
    import cadquery as cq

    solid = (
        cq.Workplane("XY")
        .box(10, 10, 5)
        .edges("|Z")
        .fillet(0.5)
    )
    show_object(solid)

##  Setup Notes (kept here for future use)

### Installing Miniforge (recommended lightweight conda)
    If conda is not installed, you can set up **Miniforge** — a minimal, open-source conda distribution

        # Download Miniforge installer (macOS example)
            curl -L -o Miniforge3.sh "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"

        # Run the installer
            Miniforge3.sh -b -p $HOME/miniforge3

        # Activate conda
            source $HOME/miniforge3/bin/activate

###  Environment setup
        Create and activate a new conda environment:
            conda create -n cq python=3.11
            conda activate cq

###  Install dependencies

    Install CadQuery and CQ-Editor:
        conda install -c conda-forge -c cadquery cadquery cq-editor

    Verify installation
        Check that CadQuery is installed and working:
            python -c "import cadquery as cq; print(cq.Workplane('XY').box(1,2,3))"
        If everything is fine, open CQ-Editor with:
            cq-editor

##  Visualization
    Each model was rendered and exported to PNG in isometric view using CQ-Editor

##  Author
    [Baukova Liudmila](https://github.com/bauklu)







