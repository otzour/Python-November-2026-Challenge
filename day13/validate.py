import json
import sys
from pathlib import Path

TIMELINES_DIR = Path(__file__).resolve().parent / "timelines"

errors = []
warnings = []
timelines = {}
graph = {}


def unique_keys(pairs):
    result = {}

    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key: {key}")

        result[key] = value

    return result


def load_timelines():
    for path in sorted(TIMELINES_DIR.glob("timeline*.json")):
        try:
            data = json.loads(
                path.read_text(encoding="utf-8"),
                object_pairs_hook=unique_keys
            )

            if not isinstance(data, dict):
                errors.append(f"{path.name}: Invalid timeline structure.")
                continue

            if not isinstance(data.get("scenes"), dict):
                errors.append(f"{path.name}: Missing or invalid scenes.")
                continue

            timelines[path.stem] = data

        except (OSError, ValueError) as error:
            errors.append(f"{path.name}: {error}")

    for number in range(1, 7):
        name = f"timeline{number}"

        if name not in timelines:
            errors.append(f"Missing timeline: {name}")


def resolve_reference(timeline, reference, location):
    if reference is None:
        return None

    if not isinstance(reference, str):
        errors.append(f"{location}: Invalid reference: {reference}")
        return None

    if reference.startswith("timeline"):
        target_timeline, separator, target_scene = reference.partition(":")

        if target_timeline not in timelines:
            errors.append(
                f"{location}: Unknown timeline '{target_timeline}'."
            )
            return None

        if not separator:
            target_scene = timelines[target_timeline].get("start")

    else:
        target_timeline = timeline
        target_scene = reference

    if not isinstance(target_scene, str):
        errors.append(f"{location}: Invalid target scene.")
        return None

    if target_scene not in timelines[target_timeline]["scenes"]:
        errors.append(
            f"{location}: Unknown scene "
            f"'{target_timeline}:{target_scene}'."
        )
        return None

    return target_timeline, target_scene


def validate_timelines():
    for timeline_name, timeline in timelines.items():
        scenes = timeline["scenes"]

        if timeline.get("start") is None:
            errors.append(f"{timeline_name}: Missing start scene.")
        else:
            resolve_reference(
                timeline_name,
                timeline["start"],
                f"{timeline_name}:start"
            )

        for scene_name, scene in scenes.items():
            location = f"{timeline_name}:{scene_name}"
            node = (timeline_name, scene_name)

            graph[node] = set()

            if not isinstance(scene, dict):
                errors.append(f"{location}: Invalid scene structure.")
                continue

            references = []

            if "question" in scene:
                question = scene["question"]

                if not isinstance(question, str) or not question.strip():
                    errors.append(f"{location}: Invalid question.")

                elif "choices" in scene:
                    choices = scene["choices"]

                    if not isinstance(choices, dict) or not choices:
                        errors.append(f"{location}: Invalid choices.")
                    else:
                        references.extend(choices.values())

                else:
                    for answer in ("yes", "no"):
                        if answer not in scene:
                            errors.append(
                                f"{location}: Missing '{answer}' branch."
                            )
                        else:
                            references.append(scene[answer])
                            

            elif "condition" in scene:
                condition = scene["condition"]

                if not isinstance(condition, dict):
                    errors.append(f"{location}: Invalid condition.")

                else:
                    items = condition.get("items")

                    if not isinstance(items, list):
                        errors.append(f"{location}: Invalid item list.")

                    for answer in ("yes", "no"):
                        if answer not in condition:
                            errors.append(
                                f"{location}: Missing '{answer}' branch."
                            )
                        else:
                            references.append(condition[answer])

            elif "next" in scene:
                references.append(scene["next"])

            for reference in references:
                target = resolve_reference(
                    timeline_name,
                    reference,
                    location
                )

                if target is not None:
                    graph[node].add(target)


def check_reachability():
    if "timeline1" not in timelines:
        return

    start = timelines["timeline1"].get("start")

    if not isinstance(start, str):
        return

    start_node = ("timeline1", start)

    if start_node not in graph:
        return

    visited = set()
    pending = [start_node]

    while pending:
        node = pending.pop()

        if node in visited:
            continue

        visited.add(node)
        pending.extend(graph.get(node, set()) - visited)

    for timeline, scene in sorted(set(graph) - visited):
        warnings.append(
            f"Unreachable scene: {timeline}:{scene}"
        )


def main():
    load_timelines()
    validate_timelines()
    check_reachability()

    scene_count = sum(
        len(timeline["scenes"])
        for timeline in timelines.values()
    )

    print(
        f"Loaded {len(timelines)} timelines "
        f"and {scene_count} scenes."
    )

    for error in errors:
        print(f"ERROR: {error}")

    for warning in warnings:
        print(f"WARNING: {warning}")

    print()
    print(f"{len(errors)} errors, {len(warnings)} warnings.")

    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()