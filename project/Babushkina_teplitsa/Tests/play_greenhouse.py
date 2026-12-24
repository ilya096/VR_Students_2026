"""Greenhouse input regression for an isolated UE 5.7 editor session, no HMD."""
import time
import traceback

import unreal as u


editor = u.get_editor_subsystem(u.LevelEditorSubsystem)
gs = u.GameplayStatics
world = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
assert world.get_path_name().startswith("/Game/VRTemplate/VRTemplateMap.")
assert not editor.is_in_play_in_editor()
u.SystemLibrary.execute_console_command(world, "MAP CHECK")


def log(*args):
    u.log("GHQA " + " ".join(map(str, args)))


def get(obj, name):
    return obj.get_editor_property(name)


def action(name):
    folder = "/Game/XRFramework/Input/Actions/"
    if name == "SmoothWalk":
        folder = "/Game/StudentVR/Movement/"
    elif name.startswith("Hand_"):
        folder += "Hands/"
    asset = u.load_asset(folder + "IA_" + name)
    assert asset, name
    return asset


def play(w, session):
    second = session == 2
    pawn = gs.get_player_pawn(w, 0)
    assert pawn.get_class().get_name() == "BP_SmoothVRPawn_C"
    assert gs.get_game_mode(w).get_class().get_name() == "BP_StudentVRGameMode_C"
    hands = {m.get_name() for m in pawn.get_components_by_class(u.SkeletalMeshComponent)
             if m.get_anim_instance()}
    assert hands >= {"HandLeft", "HandRight"}
    q, = [a for a in gs.get_all_actors_of_class(w, u.Actor)
          if a.get_class().get_name() == "BP_QuestManager_C"]
    note, can, tap, plant, food, book, glasses, clue = [
        get(q, k) for k in ("Note", "WateringCan", "WaterTap", "Plant",
                            "Fertilizer", "Notebook", "Glasses", "HiddenClue")]
    left, right = ("Right", "Left") if second else ("Left", "Right")
    controllers = {s: get(pawn, "MotionController" + s + "Grip") for s in (left, right)}
    subs = [s for s in u.ObjectIterator(u.EnhancedInputLocalPlayerSubsystem)
            if "Default__" not in s.get_name()]
    sub, = subs
    axes = {s: 0.0 for s in controllers}
    actions = {key: action(key) for key in ["SmoothWalk", "Turn"] +
               [stem.format(s) for s in controllers for stem in
                ("Grab_{}_Pressed", "Grab_{}_Released", "Hand_IndexCurl_{}")]}

    def inject(key, x, y=0):
        sub.inject_input_vector_for_action(actions[key], u.Vector(x, y, 0), [], [])

    def frame(trigger=None, move=None, turn=0):
        for s, amount in axes.items():
            inject("Grab_" + s + "_Pressed", amount)
            inject("Grab_" + s + "_Released", amount)
            inject("Hand_IndexCurl_" + s, 0.9 if trigger == s else 0)
        if move:
            inject("SmoothWalk", *move)
        if turn:
            inject("Turn", turn)
        yield

    def wait(seconds):
        start = gs.get_time_seconds(w)
        while gs.get_time_seconds(w) - start < seconds:
            yield from frame()

    def move_hand(side, position):
        controllers[side].set_world_location(position, False, True)

    def grab(obj, side, strength=0.7):
        assert not axes[side]
        move_hand(side, get(obj, "Grip").get_world_location())
        axes[side] = strength
        yield from frame()
        assert get(obj, "Held") and get(pawn, "HeldComponent" + side) == get(obj, "Grip"), (
            "grab", side, obj.get_name(), get(pawn, "HeldComponent" + side))

    def drop(obj, side):
        axes[side] = 0.0
        yield from frame()
        assert not get(obj, "Held") and not get(pawn, "HeldComponent" + side), ("drop", side)

    def use(side):
        yield from frame(trigger=side)
        yield from frame()

    def step(expected):
        yield from wait(0.35)
        actual = get(q, "QuestStep")
        assert actual == expected, ("step", expected, actual)
        log("step", actual, "water", get(can, "Quantity"),
            "care", get(plant, "Watered"), get(plant, "Fertilized"))

    log("session", session)
    assert not get(clue, "IsActive") and not get(glasses, "Available")
    assert not get(plant, "Watered") and not get(plant, "Fertilized")
    assert not get(can, "Quantity") and not can.is_overlapping_actor(tap)
    assert "test 123" not in str(get(book, "DisplayText"))
    water = get(can, "Cylinder")
    tint = get(glasses, "LensTint")
    foliage = get(plant, "Visual")
    pot = foliage.get_material(1)
    original = foliage.get_material(0)

    def verify_leaves():
        watered = get(plant, "Watered")
        fed = get(plant, "Fertilized")
        assert foliage.get_material(1) == pot
        leaves = foliage.get_material(0)
        if not (watered or fed):
            assert leaves == original
            return
        assert isinstance(leaves, u.MaterialInstanceDynamic)
        color = leaves.get_vector_parameter_value("Color_Tint")
        wanted = ((0.238, 0.71, 0.076) if watered and fed else
                  (0.185, 0.52, 0.065) if watered else (0.385, 0.61, 0.024))
        actual = (color.r, color.g, color.b)
        assert all(abs(a - b) < 0.001 for a, b in zip(actual, wanted)), actual

    assert not get(tint, "enabled") and not water.is_visible()
    verify_leaves()
    yield from step(0)
    for x, y in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        before = pawn.get_actor_location()
        yield from frame(move=(x, y))
        delta = pawn.get_actor_location() - before
        log("stick", x, y, delta)
        assert delta.x * y + delta.y * x > 0 and abs(delta.x * x + delta.y * y) < 0.01
        stopped = pawn.get_actor_location()
        yield from frame()
        assert (pawn.get_actor_location() - stopped).length() < 0.01
    yaw = pawn.get_actor_rotation().yaw
    yield from frame(turn=1)
    yield from frame(turn=1)
    assert abs(abs(pawn.get_actor_rotation().yaw - yaw) - 45) < 0.01
    yield from frame()
    yield from frame(turn=-1)
    assert abs(pawn.get_actor_rotation().yaw - yaw) < 0.01
    log("motion OK")
    # Each rail starts at its original editor transform. In play both panels close.
    rails = sorted(gs.get_all_actors_of_class(w, u.load_class(
        None, "/Game/StudentVR/Greenhouse/BP_SlidingDoorLeaf.BP_SlidingDoorLeaf_C")),
        key=lambda a: a.get_actor_location().y)
    assert len(rails) == 2
    panels = [get(r, "DoorPanel") for r in rails]
    grips = [get(r, "HandleGrip") for r in rails]
    jamb, = [a for a in gs.get_all_actors_of_class(w, u.StaticMeshActor)
             if a.get_name() == "StaticMeshActor_34"]
    assert str(jamb.static_mesh_component.get_collision_profile_name()) == "NoCollision"

    def check_panel(index, opened):
        door = panels[index]
        anchor = rails[index].get_actor_location()
        direction = -1 if index == 0 else 1
        expected = anchor + u.Vector(0, direction * (opened - 60.3), 0)
        assert (door.get_actor_location() - expected).length() < 0.1, (
            index, door.get_actor_location(), expected)
        assert get(rails[index], "HandleZone").get_attach_parent() == get(rails[index], "Carriage")
        assert "CUSTOM" in str(get(grips[index], "GrabType"))
        assert door.get_attach_parent_actor() == rails[index]
        assert abs(door.get_actor_rotation().yaw - direction * 90) < 0.1

    for i, g in enumerate(grips):
        log("leaf", i, panels[i].get_actor_location(), g.get_world_location(),
            get(g, "GrabType"), get(rails[i], "HandleZone").get_collision_enabled())
        check_panel(i, 0)
    if session == 1:
        initial = pawn.get_actor_location()
        pawn.set_actor_location(u.Vector(553, 441, initial.z), False, True)

        def walk(seconds):
            start = gs.get_time_seconds(w)
            while gs.get_time_seconds(w) - start < seconds:
                yield from frame(move=(0, 1))
            yield from frame()

        def press(side, point, index=None):
            move_hand(side, point)
            axes[side] = 0.7
            yield from frame()
            expected = None if index is None else grips[index]
            assert get(pawn, "HeldComponent" + side) == expected, (
                "door grip", side, index, get(pawn, "HeldComponent" + side))

        def release(side):
            axes[side] = 0.0
            yield from frame()
            assert not get(pawn, "HeldComponent" + side)

        yield from walk(0.65)
        log("blocked", pawn.get_actor_location())
        assert 570 < pawn.get_actor_location().x < 596
        yield from press(right, u.Vector(609, 364, 95))
        yield from release(right)
        yield from press(right, u.Vector(607, 403, 127))
        yield from release(right)
        start = grips[0].get_world_location() + u.Vector(-7, 0, 0)
        yield from press(left, start, 0)
        yield from press(right, start)
        yield from release(right)
        move_hand(left, start + u.Vector(4, -19, 9))
        yield from wait(0.08)
        check_panel(0, 19)
        check_panel(1, 0)
        yield from release(left)
        move_hand(left, initial)
        yield from wait(0.15)
        check_panel(0, 19)
        for i, side in enumerate((right, left)):
            yield from press(side, grips[i].get_world_location() + u.Vector(-7, 0, 0), i)
        for i, side in enumerate((right, left)):
            move_hand(side, grips[i].get_world_location() + u.Vector(-7, 72 if i else -72, 0))
        yield from wait(0.12)
        for i, side in enumerate((right, left)):
            check_panel(i, 48.3)
            yield from release(side)
        # An attempted close must not trap the player in the doorway.
        start_time = gs.get_time_seconds(w)
        while pawn.get_actor_location().x < 608:
            assert gs.get_time_seconds(w) - start_time < 1, "blocked by open door"
            yield from frame(move=(0, 1))
        yield from wait(0.1)
        for i, side in enumerate((left, right)):
            pos = grips[i].get_world_location() + u.Vector(-7, 0, 0)
            yield from press(side, pos, i)
            move_hand(side, pos + u.Vector(0, -70 if i else 70, 0))
            yield from wait(0.1)
            yield from release(side)
        log("clearance", panels[1].get_actor_location().y - panels[0].get_actor_location().y - 144)
        assert panels[1].get_actor_location().y - panels[0].get_actor_location().y > 186
        yield from walk(0.55)
        log("crossed", pawn.get_actor_location())
        assert pawn.get_actor_location().x > 654
        for i, side in enumerate((left, right)):
            pos = grips[i].get_world_location() + u.Vector(7, 0, 0)
            yield from press(side, pos, i)
            move_hand(side, pos + u.Vector(0, -70 if i else 70, 0))
            yield from wait(0.08)
            yield from release(side)
            check_panel(i, 0)
        pawn.set_actor_location(initial, False, True)
        yield from frame()
        log("sliding door OK")
    # Drop on the same flat patch with a small pitch. Leave the grip sphere
    # accessible while the physics-only footprint settles on the floor.
    if session == 1:
        for index, obj in enumerate((note, can, food, glasses, book)):
            side = (left, right)[index % 2]
            origin = obj.get_actor_location()
            yield from grab(obj, side)
            hand = controllers[side]
            rotation = hand.get_world_rotation()
            hand.set_world_rotation(u.Rotator(roll=0, pitch=12, yaw=0), False, True)
            move_hand(side, u.Vector(110, 350, 112))
            yield from frame()
            yield from drop(obj, side)
            hand.set_world_rotation(rotation, False, True)
            body = get(obj, "Body")
            assert body.is_simulating_physics()
            yield from wait(1.7)
            resting = obj.get_actor_location()
            yield from wait(0.5)
            drift = (obj.get_actor_location() - resting).length()
            spin = body.get_physics_angular_velocity_in_degrees().length()
            speed = body.get_physics_linear_velocity().length()
            floor = u.SystemLibrary.get_component_bounds(get(obj, "SolidFootprint"))
            bottom = floor[0].z - floor[1].z
            log("floor", obj.get_name(), "drift", drift, "spin", spin, "speed", speed,
                "bottom", bottom, "position", obj.get_actor_location())
            assert drift < 2 and spin < 10 and speed < 5
            assert -2 < bottom < 3 and (resting - u.Vector(110, 350, resting.z)).length() < 55
            if obj == can:
                # Pick it up before the return timer expires, then tip onto its side.
                other = left if side == right else right
                yield from grab(obj, other)
                assert not body.is_simulating_physics()
                move_hand(other, u.Vector(110, 350, 105))
                yield from wait(2.1)
                assert get(obj, "Held") and (obj.get_actor_location() - origin).length() > 100
                other_hand = controllers[other]
                saved = other_hand.get_world_rotation()
                other_hand.set_world_rotation(u.Rotator(roll=0, pitch=82, yaw=0), False, True)
                move_hand(other, u.Vector(110, 350, 112))
                yield from frame()
                yield from drop(obj, other)
                other_hand.set_world_rotation(saved, False, True)
                assert body.is_simulating_physics()
                yield from wait(3.0)
                side_position = obj.get_actor_location()
                yield from wait(0.5)
                drift = (obj.get_actor_location() - side_position).length()
                spin = body.get_physics_angular_velocity_in_degrees().length()
                log("regrab", side_position, "drift", drift, "spin", spin)
                assert drift < 2 and spin < 10 and body.is_simulating_physics()
                assert (side_position - u.Vector(110, 350, side_position.z)).length() < 40
            yield from wait(0.9 if obj == can else 2.1)
            assert (obj.get_actor_location() - origin).length() < 0.1
            assert not body.is_simulating_physics()
        log("drop stability OK")
    if session == 3:
        # The teaching GDD permits either order. The notebook must be read after care.
        yield from grab(food, left)
        move_hand(left, plant.get_actor_location())
        yield from use(left)
        yield from drop(food, left)
        assert get(plant, "Fertilized") and not get(plant, "IsActive")
        verify_leaves()
        yield from grab(book, right)
        yield from use(right)
        yield from drop(book, right)
        yield from step(0)
    yield from grab(glasses, right)
    yield from use(right)
    assert not get(clue, "IsActive") and not get(tint, "enabled")
    yield from grab(note, left, 1.0)
    yield from use(left)
    popup = note.get_component_by_class(u.WidgetComponent)
    assert get(note, "IsActive") and popup.is_visible()
    yield from drop(note, left)
    assert not popup.is_visible() and get(glasses, "Held")
    yield from drop(glasses, right)
    yield from step(1)
    log("independent hands OK")
    home = can.get_actor_location()
    yield from grab(can, right)
    yield from step(2)
    move_hand(right, plant.get_actor_location())
    yield from use(right)
    assert not get(plant, "Watered") and not water.is_visible()
    verify_leaves()
    move_hand(right, tap.get_actor_location())
    assert water.is_visible() and get(can, "Quantity") == 1
    if not second:
        yield from step(3)
    move_hand(right, plant.get_actor_location())
    yield from use(right)
    assert get(plant, "Watered") and not get(can, "Quantity")
    assert not water.is_visible()
    verify_leaves()
    if session == 3:
        yield from wait(0.45)
        yield from step(6)
    else:
        yield from step(4)
    move_hand(right, tap.get_actor_location())
    move_hand(right, plant.get_actor_location())
    yield from use(right)
    assert water.is_visible() and get(can, "Quantity") == 1, "duplicate watering"
    move_hand(right, u.Vector(110, 350, 60))
    yield from drop(can, right)
    yield from wait(0.65)
    log("drop", can.get_actor_location())
    if session != 3:
        yield from grab(food, left)
        yield from step(5)
        move_hand(left, u.Vector(850, 300, 100))
        yield from use(left)
        assert not get(plant, "Fertilized")
        move_hand(left, plant.get_actor_location())
        yield from use(left)
        yield from use(left)
        assert get(plant, "Fertilized") and get(plant, "IsActive")
        yield from drop(food, left)
    yield from step(6)
    verify_leaves()
    yield from grab(book, right)
    yield from use(right)
    assert get(book, "IsActive")
    yield from drop(book, right)
    yield from step(7)
    assert get(glasses, "Available")
    yield from grab(glasses, left)
    yield from use(left)
    assert get(clue, "IsActive") and not get(tint, "enabled")
    yield from drop(glasses, left)
    yield from step(8)
    assert glasses.get_attach_parent_actor() == pawn and get(tint, "enabled")
    assert not u.SystemLibrary.is_timer_active(q, "check_quest")
    yield from grab(glasses, right)
    assert not get(clue, "IsActive") and not get(tint, "enabled")
    yield from use(right)
    assert get(clue, "IsActive") and not get(tint, "enabled")
    yield from drop(glasses, right)
    yield from step(8)
    yield from wait(4.2)
    log("recovered", can.get_actor_location(), home)
    assert (can.get_actor_location() - home).length() < 0.1
    assert glasses.get_attach_parent_actor() == pawn and get(tint, "enabled")
    assert get(q, "QuestStep") == 8
    log("water, leaves, worn tint OK")
    log("PASS", session)


def run():
    for session in (1, 2, 3):
        editor.editor_request_begin_play()
        yield
        while True:
            worlds = u.EditorLevelLibrary.get_pie_worlds(False)
            if worlds and gs.get_time_seconds(worlds[0]) > 0.6:
                break
            yield
        yield from play(worlds[0], session)
        editor.editor_request_end_play()
        yield
        while editor.is_in_play_in_editor():
            yield
        yield
    log("DONE")


def close():
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)


def tick(dt):
    try:
        if time.monotonic() > end:
            raise TimeoutError("PIE did not finish")
        next(seq)
    except StopIteration:
        close()
    except Exception:
        log("FAIL", traceback.format_exc().replace("\n", " | "))
        if editor.is_in_play_in_editor():
            editor.editor_request_end_play()
        close()


end = time.monotonic() + 180
seq = run()
u.EditorPythonScripting.set_keep_python_script_alive(True)
handle = u.register_slate_post_tick_callback(tick)
