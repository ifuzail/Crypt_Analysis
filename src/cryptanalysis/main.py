from config import driver
from database.surah_repo import create_surah 
import os


# def test_connection():

#     with driver.session() as session:

#         result = session.run(
#             "RETURN 'Connected Successfully!' AS message"
#         )

#         print(result.single()["message"])


# test_connection()
# driver.close()


create_surah(1, "Al-Fatihah", "The Opening")
