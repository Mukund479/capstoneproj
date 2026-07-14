import subprocess

def terraform_plan():

    result = subprocess.run(
        ["terraform", "plan"],
        cwd="terraform",
        capture_output=True,
        text=True
    )

    print(result.stdout)

    return result.returncode
