# scripts/seed_database.py

from database.repository import Repository


def main():
    repo = Repository()

    for i in range(5):
        identity = f"test_person_{i}"
        visitor = repo.get_or_create_visitor(identity)
        repo.create_session(visitor.id)

    repo.close()
    print("Database seeded.")


if __name__ == "__main__":
    main()