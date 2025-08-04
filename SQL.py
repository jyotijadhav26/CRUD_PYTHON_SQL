import mysql.connector

my_db={ 
    'host' : 'localhost',
    'user' :'root',
    'password' :'123789',
    'database' :'school'
}
        



conn=mysql.connector.connect(**my_db)

cursor=conn.cursor()
# create_query = '''
#     CREATE TABLE student(
#         Id INT PRIMARY KEY,
#         Name VARCHAR(10) NOT NULL,
#         Age INT NOT NULL,
#         City VARCHAR(10) 
#     )
# '''

# cursor.execute(create_query)


# cursor.execute
# print(cursor.execute('SHOW TABLES;'))
# print(cursor.fetchall())

# print("✅ Table 'student' created successfully.")


print("Welcome to the CRUD operation!!!!")
print("Press 1 for Add Operation")
print("Press 2 for Update Operation")
print("Press 3 for Delete Operation")
print("Press 4 for Display ")
print("Press 5 for EXIT ")


while True:
    
    choice=input("\n Enter your choice(1-5) : ")
    
    if choice == '1':
    #   if conn:
            
        print('Add Operation')
        Id=int(input('Enter your Id: '))
        Name=input("Enter your name: ")
        Age=int(input("Enter your Age: "))
        City=input("Enter your city: ")
        insert_que='''INSERT INTO student
            (Id,Name,Age,City)
            VALUES
            (%s,%s,%s,%s)
        '''
        cursor.execute(insert_que,(Id,Name,Age,City))
        print("Successfilly Added!!")
        conn.commit()
        cursor.close()
        
    elif choice == '2':
        print('Update Operation')
        if conn:
            
            Id=int(input('Enter your Id: '))
            Name=input("Enter your name: ")
            Age=int(input("Enter your Age: "))
            City=input("Enter your city: ")
            
            update_que='''UPDATE student
                SET Name=%s,Age=%s,City=%s
                where Id=%s         
            '''
            
        cursor.execute(update_que,(Name if Name is not None else None,Age if Age is not None else None,City if City is not None else None,Id))
        conn.commit()
        print("Updated Suceessfully....!!")
        
        # cursor.close()
        
    elif choice == '3':
        print('Delete Operation')  
        
        if conn:
            
            Id=int(input('Enter your Id: '))
            delete_que='''DELETE FROM student
                WHERE Id=%s
            
            '''
        cursor.execute(delete_que,Id,)
        conn.commit()
        print("DELETED SUCCESSFULLY....!!!")
            
            
         
        
    elif choice == '4':
        
        print('Display Operation')
        if conn:

            display='SELECT * FROM student'
        cursor.execute(display)
        table=cursor.fetchall()
        
        print(table)
    
        conn.commit()
        cursor.close()
        
    elif choice == '5':
        print('Exited Successfullly !!!!')
        break


        
