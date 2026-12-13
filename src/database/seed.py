from src.database.connection import SessionLocal, Base, engine
from src.model.creature import Creature
from src.model.explorer import Explorer


def seed_database():
    # Ensure tables exist
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        # Avoid inserting duplicates when running the script again
        if db.query(Creature).count() == 0:
            creatures = [
                Creature(
                    name="Mokele-Mbembe",
                    country="Republic of Congo",
                    area="Likouala Swamp",
                    description="A legendary dinosaur-like creature believed to inhabit the Congo River basin.",
                    aka="The River Monster",
                ),
                Creature(
                    name="Loch Ness Monster",
                    country="Scotland",
                    area="Loch Ness",
                    description="A mysterious aquatic creature reportedly spotted in the deep waters of Loch Ness.",
                    aka="Nessie",
                ),
                Creature(
                    name="Chupacabra",
                    country="Puerto Rico",
                    area="Rural regions",
                    description="A legendary creature said to attack livestock and drain their blood.",
                    aka="Goat Sucker",
                ),
                Creature(
                    name="Yeti",
                    country="Nepal",
                    area="Himalayan Mountains",
                    description="A large, ape-like creature said to inhabit the snowy Himalayan mountains.",
                    aka="Abominable Snowman",
                ),
                Creature(
                    name="Jersey Devil",
                    country="United States",
                    area="Pine Barrens, New Jersey",
                    description="A winged creature from local folklore, described with hooves, wings and a long tail.",
                    aka="Leeds Devil",
                ),
            ]

            db.add_all(creatures)

        if db.query(Explorer).count() == 0:
            explorers = [
                Explorer(
                    name="Charles Darwin",
                    country="United Kingdom",
                    description="Naturalist known for his contributions to evolutionary biology.",
                ),
                Explorer(
                    name="David Livingstone",
                    country="Scotland",
                    description="Explorer and missionary known for his travels across Africa.",
                ),
                Explorer(
                    name="Henry Morton Stanley",
                    country="Wales",
                    description="Explorer and journalist known for expeditions in Central Africa.",
                ),
                Explorer(
                    name="Ernest Shackleton",
                    country="Ireland",
                    description="Polar explorer famous for Antarctic expeditions.",
                ),
                Explorer(
                    name="Roald Amundsen",
                    country="Norway",
                    description="Polar explorer who led the first successful expedition to the South Pole.",
                ),
            ]

            db.add_all(explorers)

        db.commit()

        print("Database seeded successfully!")

    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
