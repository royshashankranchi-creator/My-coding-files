# 🛂 Access Control Scanner Challenge
#
# 1. Create a set of revoked badge numbers.
# 2. Create two empty lists: "approved" and "denied".
# 3. Start a loop to collect visitor info:
#    - Ask for the visitor's name (or type "done" to finish).
#    - If the name is "done", exit the loop.
#    - Otherwise, ask for their badge number.
#    - Check if the badge is revoked:
#        • If revoked: add the name to "denied" and display "ACCESS DENIED".
#        • If not: add the name to "approved" and display "ACCESS GRANTED".
# 4. Print the final "Access Summary" for "✅ Approved Visitors" & "⛔️ Denied Visitors":
#    - Sort both lists alphabetically.
#    - Display the total number of approved and denied visitors.



revoked_badge_num = {"32" ,"45","89","101","150"}
approved = []
denied = []

while True :
    name = [input(" enter name ? (type 'done' to finish) :")]
    if name[-1].lower() == "done" :
        break
    badge_num = input("type your badge num").strip().upper()
    
    if badge_num in revoked_badge_num :
        denied.append(name)
        print(f'(access denied {name} : badge revoked )')
    else :
        approved.append(name)
        print(f'access granted {name}  ')
           
print("===== Access Summary =====")

print("✅ Approved Visitors:")
for person in sorted(approved):
  print(f" - {person}")

print("⛔️ Denied Visitors:")
for person in sorted(denied):
  print(f" - {person}")

print(f"Total Approved: {len(approved)}")
print(f"Total Denied: {len(denied)}")           


     
    

