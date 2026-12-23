from database.DB_connect import DBConnect
from model.airport import Airport
from model.tratta import Tratta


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
                    having count( distinct f.AIRLINE_ID ) >= %s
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

    @staticmethod
    def getAllEdges2(idMap):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT f.ORIGIN_AIRPORT_ID ,f.DESTINATION_AIRPORT_ID, count(*) as peso
                from flights f 
                group by f.ORIGIN_AIRPORT_ID ,f.DESTINATION_AIRPORT_ID
                order by f.ORIGIN_AIRPORT_ID
        """
        cursor.execute(query)

        for row in cursor:
            #costruisco un tupla con gli oggetti degli areoporti
            #result.append(idMap([row["ORIGIN_AIRPORT_ID"]],
                        #idMap(row["DESTINATION_AIRPORT_ID"]),
                        #row["peso"]))
            #creo oggetti di tipo tratta
            result.append(Tratta(idMap[row["ORIGIN_AIRPORT_ID"]],
                        idMap[row["DESTINATION_AIRPORT_ID"]],
                        row["peso"]))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllEdges3(idMap):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT t1.ORIGIN_AIRPORT_ID, t1.DESTINATION_AIRPORT_ID, coalesce(t1.N,0) + coalesce(t2.N,0) as peso
            FROM (SELECT f.ORIGIN_AIRPORT_ID ,f.DESTINATION_AIRPORT_ID, count(*) as N
            from flights f 
            group by f.ORIGIN_AIRPORT_ID ,f.DESTINATION_AIRPORT_ID
            order by f.ORIGIN_AIRPORT_ID) t1
            left JOIN (SELECT f.ORIGIN_AIRPORT_ID ,f.DESTINATION_AIRPORT_ID, count(*) as N
            from flights f 
            group by f.ORIGIN_AIRPORT_ID ,f.DESTINATION_AIRPORT_ID
            order by f.ORIGIN_AIRPORT_ID) t2
            on t1.ORIGIN_AIRPORT_ID = t2.DESTINATION_AIRPORT_ID and 
            t1.DESTINATION_AIRPORT_ID = t2.ORIGIN_AIRPORT_ID 
            where t1.ORIGIN_AIRPORT_ID < t1.DESTINATION_AIRPORT_ID or t2.ORIGIN_AIRPORT_ID is Null
    """
        cursor.execute(query)

        for row in cursor:
            result.append(Tratta(idMap[row["ORIGIN_AIRPORT_ID"]],
                                idMap[row["DESTINATION_AIRPORT_ID"]],
                                row["peso"]))

        cursor.close()
        conn.close()
        return result

