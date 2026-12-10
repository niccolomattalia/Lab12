from database.DB_connect import DBConnect
from model.magazzino import Magazzino
class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO

    @staticmethod
    def get_magazzino():
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None

        cursor = cnx.cursor(dictionary = True)

        query = """
                    SELECT *
                    FROM magazzino
        """

        results = {}
        try:
            cursor.execute(query)
            for row in cursor:
                m = Magazzino(**row)
                results[m.id] = m
            return results

        except Exception as e:
            print(f"Errore esecuzione query: {e}")
        finally:
            cursor.close()
            cnx.close()



    @staticmethod
    def get_magazzini_interessati(year):
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None

        cursor = cnx.cursor(dictionary = True)
        query = """
                    SELECT r.id_magazzino1, r.id_magazzino2, r.distanza, r.tipo_strada
                    FROM rotta r
                    WHERE r.anno <= %s 
                
        """
        results = []
        try:
            cursor.execute(query, (year,))
            for row in cursor:
                results.append((row["id_magazzino1"], row["id_magazzino2"], row["distanza"], row["tipo_strada"]))
            return results

        except Exception as e:
            print(f"Errore esecuzione query: {e}")

        finally:
            cursor.close()
            cnx.close()