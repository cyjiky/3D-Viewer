# 3D-Viewer
Програма для показу тривимірної графіки

### Діаграма #include-ієрархії модулів

```mermaid
flowchart TD
    main["main"]
    store["store"]
    render["render"]
    math3d["math_3d"]
    toolbar["toolbar"]

    subgraph const_pkg["const"]
        const_init["__init__"]
        figures["figures"]
        actions["actions"]
    end

    main -->|"SHAPES, ACTIONS, SPEED"| const_init
    main -->|"Store"| store
    main -->|"Toolbar"| toolbar
    main -->|"Render"| render

    store -->|"SHAPES"| const_init

    render -->|"Vector3"| math3d

    const_init -->|"SHAPES"| figures
    const_init -->|"ACTIONS, SPEED"| actions
```

### Діаграма класів

```mermaid
classDiagram
    class Main {
        +root
        +Store store
        +canvas
        #Toolbar _toolbar
        #Render _render
        +__init__(root)
    }

    class Store {
        +str curr_tool
        +bool wireframe
        +bool show_edges
        +bool autorotate
        +__init__()
        +points() list
        +edges() list
        +faces() list
    }

    class Vector3 {
        +int scale
        +int distance
        +__init__() None
        +project_point(x, y, z) tuple
        +rotate_x(x, y, z, angle) tuple
        +rotate_y(x, y, z, angle) tuple
        +rotate_z(x, y, z, angle) tuple
    }

    class Render {
        +root
        +canvas
        +Store store
        +int speed
        +int angle_x
        +int angle_y
        +int angle_z
        +__init__(root, canvas, store, speed)
        #_draw()
        #_animate()
    }

    class Toolbar {
        +root
        +dict OBJ
        +dict ACTIONS
        +Store store
        +dict btn_style
        +dict chk_style
        +dict menu_style
        +dict menu_dropdown_style
        +__init__(root, obj_arr, actions_arr, store)
        +build_button(root, name, var) None
        +build_menu(root, *args)
        +main_fnc() None
    }

    Vector3 <|-- Render
    Main *-- Store
    Main *-- Toolbar
    Main *-- Render
    Toolbar --> Store
    Render --> Store
```