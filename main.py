from hall import Hall
from guest import Guest 

def reserve(hall, guest, n):
    if hall.has_seats():
        guest.add_tickets(n)
    else:
        print("Hall is full.")


def main():
    ...


if __name__ == "__main__":
    main()


