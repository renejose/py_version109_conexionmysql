import mysql.connector


class ClienteDB:
    def __init__(self,host="localhost",user="root",contra="",database="bancario_2"):
        self.conn = mysql.connector.connect(host=host,user=user,password=contra,database=database)
        self.cursor = self.conn.cursor(dictionary=True)
        

    def insertar_cliente(self,p_tipodocumento ,p_numerodocumento ,p_nombrecompleto ,p_direccion ,p_telefono ):
        self.cursor.callproc('sp_insertarcliente',[p_tipodocumento ,p_numerodocumento ,p_nombrecompleto ,p_direccion ,p_telefono])
        print("se ha inserado con exito")
        self.conn.commit() 


    def obtener_clientes(self):
        #resultados = self.cursor.callproc('obtener_clientes_activos')      
        '''
        for result in resultados:
            print(result)
        '''
        self.cursor.callproc('obtener_clientes_activos')  

        for resultados in self.cursor.stored_results():
            return resultados.fetchall()
        

    def eliminar_cliente(self,idcliente):
        self.cursor.execute("delete from clientes where idclientes = %s",(idcliente,)) 
        print("se elimino con exito")
        self.conn.commit() 

    def cerrar_conexion(self):
        self.cursor.close() 
        self.conn.close()     



if __name__ == "__main__":
    bd = ClienteDB("localhost","root","","bancario_2")

    '''
    bd.insertar_cliente("DNI","45879686","SANDRA GAMBOA LOAIZA" ,"JR ALA RENA JHDFSHFJSDF" ,"4445589")

    lista_clientes = bd.obtener_clientes()

    for cli in lista_clientes:
        print(cli)

    '''
    bd.eliminar_cliente(53)    
    bd.cerrar_conexion()

