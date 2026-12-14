from database.DB_connect import DBConnect
from model.artist import Artist

class DAO:

    @staticmethod
    def get_all_artists():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM artist a
                """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    def get_artisti_per_grafo(self):


        cnx = DBConnect.get_connection()
        cursor = cnx.cursor()

        query = '''select a.artist_id as id_artista, a1.artist_id as id_artista, count(distinct (t.genre_id))
                    from  track t, album a, track t1, album a1
                    where t.album_id = a.id and t1.album_id =a1.id and t.genre_id = t1.genre_id and a.artist_id <> a1.artist_id 
                    group by a.artist_id , a1.artist_id '''

        cursor.execute(query)
        risultato = []

        for row in cursor:
            risultato.append(list(row))

        cursor.close()
        cnx.close()

        return risultato


    def get_artisti_numero_album(self):
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor()

        query='''select a.artist_id, count(*)
                    from album a
                    group by a.artist_id'''

        risultato = []

        cursor.execute(query)

        for row in cursor:
            risultato.append([row[0], row[1]])

        cursor.close()
        cnx.close()

        return risultato