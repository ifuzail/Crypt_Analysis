from config import driver

def create_surah(id, name_ar, name_en):
    with driver.session() as session:
        session.run(
            """
            CREATE (s:Surah {
            id: $id, 
            name_ar: $name_ar, 
            name_en: $name_en
            })
            """,
            id=id,
            name_ar=name_ar,
            name_en=name_en
    )