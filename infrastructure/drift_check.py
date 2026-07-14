import subprocess


def check_drift():

    result = subprocess.run(
        ["terraform", "plan", "-detailed-exitcode"],
        cwd="terraform"
    )

    if result.returncode == 0:
        print("No Drift Detected")

    elif result.returncode == 2:
        print("Drift Detected")

    else:
        print("Terraform Plan Failed")
