import requests
from colorama import Fore

magenta = Fore.MAGENTA
lred = Fore.LIGHTRED_EX
cyan = Fore.CYAN
red = Fore.RED
blue = Fore.BLUE

def main():
    print(f"""
{magenta}1. bravery 
{lred}2. brillance
{cyan}3. balance

          {blue}by q6w | 
""")
    houseid = int(input(f"{cyan}House: "))
    token = input(f"{cyan}Token: ")
    header={'Authorization':token}

    url = 'https://discord.com/api/v9/hypesquad/online'

    data = {'house_id': houseid}
    req = requests.post(url=url, headers=header, json=data)

    if houseid ==1:
        print(f'{magenta} GG You joined bravery')
    elif houseid==2:
        print(f'{lred}GG You joined brillance')
    elif houseid==3:
        print(f'{cyan}GG You joined balance')
    else:
        print(f'{red}ERROR : INVALID HOUSE ID')
            
main()
