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
    if session == 3:
        # The teaching GDD permits either order. The notebook must be read after care.
        yield from grab(food, left)
        move_hand(left, plant.get_actor_location())
        yield from use(left)
        yield from drop(food, left)
        assert get(plant, "Fertilized") and not get(plant, "IsActive")
        yield from grab(book, right)
        yield from use(right)
        yield from drop(book, right)
        yield from step(0)
    yield from grab(glasses, right)
    yield from use(right)
    assert not get(clue, "IsActive")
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
    assert not get(plant, "Watered")
    move_hand(right, tap.get_actor_location())
    assert get(can, "Quantity") == 1
    if not second:
        yield from step(3)
    move_hand(right, plant.get_actor_location())
    yield from use(right)
    assert get(plant, "Watered") and not get(can, "Quantity")
    if session == 3:
        yield from wait(0.45)
        yield from step(6)
    else:
        yield from step(4)
    move_hand(right, tap.get_actor_location())
    move_hand(right, plant.get_actor_location())
    yield from use(right)
    assert get(can, "Quantity") == 1, "duplicate watering"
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
    yield from grab(book, right)
    yield from use(right)
    assert get(book, "IsActive")
    yield from drop(book, right)
    yield from step(7)
    assert get(glasses, "Available")
    yield from grab(glasses, left)
    yield from use(left)
    assert get(clue, "IsActive")
    yield from drop(glasses, left)
    yield from step(8)
    assert glasses.get_attach_parent_actor() == pawn
    assert not u.SystemLibrary.is_timer_active(q, "check_quest")
    yield from grab(glasses, right)
    assert not get(clue, "IsActive")
    yield from use(right)
    assert get(clue, "IsActive")
    yield from drop(glasses, right)
    yield from step(8)
    yield from wait(4.2)
    log("recovered", can.get_actor_location(), home)
    assert (can.get_actor_location() - home).length() < 0.1
    assert glasses.get_attach_parent_actor() == pawn
    assert get(q, "QuestStep") == 8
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
