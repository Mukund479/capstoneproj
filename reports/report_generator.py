import pandas as pd

def generate_csv(users):

    df = pd.DataFrame(users)

    df.to_csv(
        "reports/users_report.csv",
        index=False
    )

    print("CSV Report Generated Successfully")


def generate_html(users):

    df = pd.DataFrame(users)

    html_content = df.to_html(index=False)

    with open("reports/users_report.html", "w") as file:
        file.write(html_content)

    print("HTML Report Generated Successfully")
