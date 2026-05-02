from datetime import datetime

PRIORITY = {
    "Placement": 3,
    "Result": 2,
    "Event": 1
}

# 🔴 Paste your FULL API response here (20+ notifications)
data = {
    "notifications": [
        { "ID": "84cea4a2...", "Type": "Result", "Message": "project-review", "Timestamp": "2026-05-02 00:02:09" },
        { "ID": "a2d3d6dc...", "Type": "Event", "Message": "tech-fest", "Timestamp": "2026-05-02 03:32:03" },
        { "ID": "28a3bc7f...", "Type": "Placement", "Message": "Microsoft Corporation hiring", "Timestamp": "2026-05-01 20:31:57" },
        { "ID": "e3bf6433...", "Type": "Result", "Message": "end-sem", "Timestamp": "2026-05-01 14:31:51" },
        { "ID": "80450499...", "Type": "Placement", "Message": "Berkshire Hathaway Inc. hiring", "Timestamp": "2026-05-01 07:31:45" },
        { "ID": "8dbda6e2...", "Type": "Placement", "Message": "Alphabet Inc. Class A hiring", "Timestamp": "2026-05-02 02:01:39" },
        { "ID": "4313f08a...", "Type": "Placement", "Message": "Apple Inc. hiring", "Timestamp": "2026-05-01 06:31:33" },
        { "ID": "c47ecc21...", "Type": "Result", "Message": "project-review", "Timestamp": "2026-05-01 17:31:27" },
        { "ID": "0177b665...", "Type": "Placement", "Message": "Tesla Inc. hiring", "Timestamp": "2026-05-02 00:01:21" },
        { "ID": "f0b01a76...", "Type": "Placement", "Message": "Visa Inc. hiring", "Timestamp": "2026-05-01 21:01:15" }
        # you can add more also
    ]
}

notifications = data["notifications"]

def get_top_10(notifications):
    # Convert timestamp string to datetime for proper sorting
    for n in notifications:
        n["parsed_time"] = datetime.strptime(n["Timestamp"], "%Y-%m-%d %H:%M:%S")

    # Sort by priority first, then by latest time
    sorted_list = sorted(
        notifications,
        key=lambda x: (PRIORITY[x["Type"]], x["parsed_time"]),
        reverse=True
    )

    return sorted_list[:10]  # Top 10

top10 = get_top_10(notifications)

print("Top 10 Notifications:\n")
for n in top10:
    print(f"{n['Type']} | {n['Message']} | {n['Timestamp']}")