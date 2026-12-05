"""Your container runtime. Start with the "Run a program" stage in the course.

Called as:
  ./your_docker.sh run <image> <command> [args...]
  ./your_docker.sh prepare <file>       (from "Build the box")
  ./your_docker.sh token <image>        (from "Ask the registry for a token")
  ./your_docker.sh manifest <image>     (from "Read the image manifest")
"""
import sys


# Set up your environment: change this to True, save, then click "Run tests".
SETUP_DONE = False


def main() -> int:
    if sys.argv[1:] == ["setup"]:  # connection test
        if not SETUP_DONE:
            print("not ready yet: set SETUP_DONE = True in app/main.py", file=sys.stderr)
            return 1
        print("ready")
        return 0
    if sys.argv[1:2] == ["prepare"] and len(sys.argv) == 3:
        # TODO (stage "Build the box"): make a box, copy the file in, list it, delete it.
        print("prepare: not implemented yet", file=sys.stderr)
        return 1
    if sys.argv[1:2] == ["token"] and len(sys.argv) == 3:
        # TODO (stage "Ask the registry for a token"): print repository, tag and token.
        print("token: not implemented yet", file=sys.stderr)
        return 1
    if sys.argv[1:2] == ["manifest"] and len(sys.argv) == 3:
        # TODO (stage "Read the image manifest"): print one line per layer.
        print("manifest: not implemented yet", file=sys.stderr)
        return 1
    if len(sys.argv) < 4 or sys.argv[1] != "run":
        print("usage: mydocker run <image> <command> [args...] | prepare <file> | token <image> | manifest <image>", file=sys.stderr)
        return 2
    image, command, args = sys.argv[2], sys.argv[3], sys.argv[4:]

    # TODO (stage "Run a program"): run command with args and wait for it to finish.
    print("not implemented yet", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
