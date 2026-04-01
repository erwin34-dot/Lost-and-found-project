from item import Item, formatDate
from datetime import datetime
import json
from rich import print
import uuid

def custom_decoder(data):
    decoded = {}
    for date, items in data.items():
        decoded[date] = {}
        for uid, item_data in items.items():
            obj = Item.__new__(Item)
            obj.item = item_data["item"]
            obj.colour = item_data["colour"]
            obj.location = item_data["location"]
            obj.desc = item_data["description"]
            obj.status = item_data["status"]
            obj.reportedBy = item_data["reportedBy"]
            obj.reportedOn = datetime.fromisoformat(item_data["reportedOn"])
            decoded[date][uid] = obj
    return decoded

def custom_encoder(obj):
    if isinstance(obj, Item):
        return obj.to_dict()
    raise TypeError(f"Object of type {type(obj)} is not JSON serializable")

def fetchDb():
    try:
        with open('db.json', 'r') as file:
            raw = json.load(file)
            db = custom_decoder(raw)        
            return db
    except FileNotFoundError:
        print("[yellow bold]Using default DB[/yellow bold]")

    return {}

def main():
    db = fetchDb()   

    print("\n[bold cyan]╔══════════════════════════════════╗[/bold cyan]")
    print("[bold cyan]║        NTU LOST AND FOUND        ║[/bold cyan]")
    print("[bold cyan]╚══════════════════════════════════╝[/bold cyan]\n")
    
    def printMenu():
        print("\n[bold cyan]Main Menu[/bold cyan]")
        print("A. Report Lost Item")
        print("B. Retrieve Lost Item")
        print("C. Exit")
        i = input("\nEnter an option: ")

        return i
    
    i = printMenu()

    while i.upper() != "C":
        if i.upper() != "A" and i.upper() != "B":
            # invalid input
            print("[dim]You have entered an invalid input[/dim]")
            i = input("\nEnter an option: ")
        
        if i.upper() == "A":
            # report lost item
            print("\n[bold magenta]╔══════════════════════════════════╗[/bold magenta]")
            print("[bold magenta]║         REPORT LOST ITEM         ║[/bold magenta]")
            print("[bold magenta]╚══════════════════════════════════╝[/bold magenta]\n")

            print("\nThank you for being a good samiritan! Please fill answer the following questions about this item.\n")
            item = input("1. What item is this?\n")
            location = input(f"2. Where did you find this lost {item}?\n")
            colour = input(f"3. What colour is the {item}?\n")
            desc = input(f"4. Give a brief description about this {item}:\n")

            print("\n[dim]You may leave this option blank[/dim]")
            user = input(f"What is your name?\n")

            missing_item = Item(location, item, colour, desc, user if user != "" else "ANNONYMOUS")
            today_date = formatDate(datetime.now().date())
            unique_id = str(uuid.uuid4())

            if today_date in db:
                db[today_date][unique_id] = missing_item
            else:
                db[today_date] = {unique_id: missing_item }
            
            with open("db.json", "w") as file:
                json.dump(db, file, default=custom_encoder, indent=4)
            
            print("\bLooks great. This item has been logged into out system! Is there anything else you would like to do?\n")

            i = printMenu()

        else:
            # retrieve lost item
            print("\n[bold green]╔══════════════════════════════════╗[/bold green]")
            print("[bold green]║        RETRIEVE LOST ITEM        ║[/bold green]")
            print("[bold green]╚══════════════════════════════════╝[/bold green]\n")

            print("\nHm, looks like you have lost something. Let's try finding it by asking you some questions.\n[dim]You may leave the inputs blank if you are unsure.[/dim]")
            
            item = input("\n1. What item is this?\n")
            location = input(f"2. Where did you lost your {item}?\n")
            colour = input(f"3. What colour is the {item}?\n")
            desc = input(f"4. Give a brief description about this {item}:\n")
            date = input(f"5. What is the date that you lost this {item}?\n")
            time = input(f"6. The estimated time that you lost this {item}?")

            results = []

            for date_key, items in db.items():
                for _, logged_item in items.items():
                    if item and item.lower() not in logged_item.item.lower():
                        continue

                    matches = []

                    if location and location.lower() in logged_item.location.lower():
                        matches.append(True)
                    if colour and colour.lower() in logged_item.colour.lower():
                        matches.append(True)
                    if desc and desc.lower() in logged_item.desc.lower():
                        matches.append(True)
                    if date and date in date_key:
                        matches.append(True)
                    if time and time.lower() in logged_item.getTimeStr().lower():
                        matches.append(True)

                    if item or matches:
                        results.append(logged_item)

            if results:
                print(f"\n[bold green]Found {len(results)} matching item(s):[/bold green]\n")

                for idx, result in enumerate(results, 1):
                    print(f"[bold yellow]Match {idx}[/bold yellow]")
                    print(result)
                    print()

                print("Are any of these items listed above correct?")
                print("[dim]Enter the match number to claim it, or press Enter to exit.[/dim]")
                choice = input("\nMatch No.: ").strip()

                if choice == "":
                    print("[dim]Invalid input. Returning to main menu.[/dim]\n")
                    i = printMenu()
                elif choice.isdigit() and 1 <= int(choice) <= len(results):
                    claimed = results[int(choice) - 1]
                    claimed.found()
                    with open("db.json", "w") as file:
                        json.dump(db, file, default=custom_encoder, indent=4)
                    print(f"\n[bold green]Great! The following item has been marked as found:[/bold green]")
                    print(claimed)
                    
                    print("\nIs there anything else you would like to do?")
                    i = printMenu()

                else:
                    print("[dim]Invalid input. Returning to main menu.[/dim]\n")
                    i = printMenu()
            else:
                print("\n[bold red]No matching items found. Please try again with different details.[/bold red]")
                i = "B"

    else:
        print("You have exited the program. Thank you for using NTU's Lost and Found System.")
        with open("db.json", "w") as file:
            json.dump(db, file, default=custom_encoder, indent=4)
        

if __name__ == "__main__":
    main()