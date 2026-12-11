# Created and owned by Shoukhin.
"""Plan dependency-safe service ordering without executing commands."""
import argparse
import json
import sys

def plan(graph):
    if not isinstance(graph, dict):
        raise ValueError("expected an object of service dependencies")
    nodes = set(graph)
    remaining = {}
    for name, dependencies in graph.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("service names must be nonempty strings")
        if not isinstance(dependencies, list) or any(not isinstance(d, str) for d in dependencies):
            raise ValueError("dependencies must be lists of names")
        if len(set(dependencies)) != len(dependencies):
            raise ValueError("duplicate dependency")
        if not set(dependencies) <= nodes:
            raise ValueError("undeclared dependency")
        remaining[name] = set(dependencies)
    waves = []
    while remaining:
        ready = sorted(name for name, deps in remaining.items() if not deps)
        if not ready:
            return {"valid": False, "blocked": sorted(remaining),
                    "startup": [], "shutdown": []}
        waves.append(ready)
        for name in ready:
            del remaining[name]
        for deps in remaining.values():
            deps.difference_update(ready)
    return {"valid": True, "blocked": [], "startup": waves,
            "shutdown": list(reversed(waves))}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    args = parser.parse_args()
    try:
        with open(args.file, encoding="utf-8") as f:
            result = plan(json.load(f))
    except (OSError, ValueError):
        parser.error("invalid dependency graph")
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1

if __name__ == "__main__":
    sys.exit(main())
