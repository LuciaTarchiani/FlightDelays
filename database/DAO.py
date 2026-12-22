from database.DB_connect import DBConnect
from model.airport import Airport


class DAO():

    @staticmethod
    def getAllAirports():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from airports a order by a.AIRPORT asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getNodes(num):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ select a.ID
                    from airports a , flights f 
                    where (a.ID =f.ORIGIN_AIRPORT_ID) or (a.ID = f.DESTINATION_AIRPORT_ID)
                    group by a.ID 
                    having count( distinct f.AIRLINE_ID ) > %s
                """
        cursor.execute(query, (num,))

        for row in cursor:
            result.append(row["ID"])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllEdgesPesati():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ select LEAST(f.ORIGIN_AIRPORT_ID, f.DESTINATION_AIRPORT_ID) as id_a1, 
        GREATEST(f.ORIGIN_AIRPORT_ID, f.DESTINATION_AIRPORT_ID) AS id_a2, count(*) as peso
        from flights f 
        group by LEAST(f.ORIGIN_AIRPORT_ID, f.DESTINATION_AIRPORT_ID),
        GREATEST(f.ORIGIN_AIRPORT_ID, f.DESTINATION_AIRPORT_ID)
                    """
        cursor.execute(query)

        for row in cursor:
            result.append((row["id_a1"], row["id_a2"], row["peso"]))

        cursor.close()
        conn.close()
        return result