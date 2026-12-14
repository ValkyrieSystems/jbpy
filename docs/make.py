import os
import pathlib
import subprocess

here = pathlib.Path(__file__).parent


def create_cli_doc():
    TOOLS_TO_INCLUDE = [
        "jbpdump",
        "jbpinfo",
    ]
    outfile = here / "src/cli.md"

    content = ["# CLI Reference"]
    for tool in TOOLS_TO_INCLUDE:
        this_help_str = subprocess.check_output(
            [tool, "--help"], text=True, env=os.environ | {"WIDTH": "70"}
        )
        content.append(f"## `{tool}`")
        content.extend(
            ["```console", f"$ {tool} --help"]
            + this_help_str.splitlines()
            + [
                "```",
                "",
            ]
        )
    outfile.write_text("\n".join(content))


create_cli_doc()
