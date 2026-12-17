from desktop import GameApp
from models.party import create_sample_party


def main():
    application = GameApp(create_sample_party())
    application.run()


if __name__ == "__main__":
    main()
