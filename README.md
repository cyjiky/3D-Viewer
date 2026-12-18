# 3D-Viewer
Програма для показу тривимірної графіки

### Обгрунтування проектного рішення. Аналіз можливих варіантів рішення завдання

Для створення програми перегляду 3D-фігур було обрано стандартну бібліотеку tkinter, яка дозволяє просто зробити вікно, кнопки та полотно для малювання. Усі розрахунки обертання й переведення 3D-точок на екран написані вручну за допомогою модуля math. Саму програму поділено на кілька файлів (математика, малювання, стан, панель керування та список фігур), завдяки чому код легко читати і в нього просто додавати нові фігури

### Теоретичні положення

Будь-яку тривимірну фігуру в програмі задано як набір точок у просторі з координатами (x, y, z), список ребер (які точки з'єднати лініями) та список граней із кольорами. Щоб фігура оберталася навколо осей X, Y та Z, координати кожної точки на кожному кроці перераховуються за формулами повороту через синус і косинус. Під час малювання кольорових граней вони спочатку сортуються від найдальших до найближчих за середньою координатою Z, щоб передні грані правильно перекривали задні

### Опис реалізації проекту

Програма побудована з кількох невеликих модулів, кожен із яких відповідає за свою частину роботи:

- main.py - запускає програму, створює головне вікно, полотно для малювання та з'єднує всі частини
- figures.py і actions.py - зберігають описи доступних 3D-фігур (куб, піраміда, кристал, тессеракт, тор тощо), кнопки керування та швидкість анімації
- store.py - зберігає поточний стан програми: яка фігура обрана і які режими увімкнено (каркас, показ ребер, автообертання)
- toolbar.py - створює верхню панель зі списком для вибору фігури та кнопками перемикання режимів
- math_3d.py - містить клас Vector3 з функціями обертання точок у просторі та їх проєкції на екран
- render.py - наслідує Vector3, у циклі оновлює кути повороту (якщо увімкнено обертання) і перемальовує фігуру на полотні у вигляді каркаса або кольорових граней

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

### Висновки

Під час виконання роботи було створено віконний графічний додаток 3D-Viewer на мові Python із модульною структурою. Логіку програми розділено на окремі незалежні файли (3D-математика, рендеринг, збереження стану, панель інструментів та опис фігур), завдяки чому код залишається зрозумілим, а додавання нових тривимірних моделей не потребує змін в основній логіці програми

Реалізовано обертання фігур навколо осей X, Y та Z. Анімацію синхронізовано з головним циклом подій tkinter, а перемикання фігур та режимів відображення (каркас, показ ребер, автообертання) миттєво оновлює зображення на полотні через спільний стан Store