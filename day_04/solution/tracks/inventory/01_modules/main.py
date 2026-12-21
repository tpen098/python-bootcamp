from desktop import InventoryApp
from models.inventory import create_sample_inventory


def main():
    application = InventoryApp(create_sample_inventory())
    application.run()


if __name__ == "__main__":
    main()
