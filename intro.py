
#     SQL
# =================

#  Structured Query Language
 
#    Data
# ===========
# data is a collection of raw facts and figures
# eg:
""" 
ID     Name       Place

01     Arun       kochi
02     Aju        Tvm
03     Anjaly     Kochi

"""
#  Processing the data and organizing it to make it a information

#   Database
# ============

#  database is the orgaixxed collection of related data
# so it can be easily acesssible etc.
  
#   Database Engines
# ====================

# Mysql,MongoDb,Oracle,postgresq

#   DBMS
# ===========
# DataBase Management System

# Dbms is a software that allows users to create , retreive , update and manage the data in the database

# user -----commmunicate(SQL)---------DBMS ------------Database
# ===================================================

# create
# insert
# update
# delete

# create database <databasename>;
 
#   wednesday  
 
#      alter
# /================\ 

#  alter table employee rename column f_name to first_name;
#  alter table employee modify email varchar(100);
 
# alter table employee add column name salary decimal(10,2);  
                            #(10.2) - means the 10 digits can accecpt at left side pf point(.) and 2 numbers at right side of the point eg: 1234567892.21
                            
# alter table employee  drop column salary;



#     update 
# ================

# update employee set age = 26 where id = 2; 
# update employee set email = 'hello@gmail.com' where id = 2;

# update employee set first_name = 'vinay',l_name ='k',age = 32,email = 'vinay@gmail.com' where id  =1;


#     delete
#   ==========

# delete from employee where id = 3;
# delete from employee;  - remove all records but small delay
# truncate table employee;  - remove all records fastly than delete

# update employee set age = null where id = 1;  - not possible when not null is already setted then can change the value only do not possible to set as null value


# update table Name
#   =========

# alter table employee rename to employees;
# RENAME TABLE employee TO employees;



# insert into employees(first_name,l_name,age,email,gender)values('abhi','g',22,'abhi@gmail.com','male'),
        #                                          ('angel','j',21,'angel@gmail.com',''female');
        
        
        
#   filter all the records of the employees who are aged above 30
 
 
# select * from employees where age > 30;

#  select * from employees where gender = 'male';


# get firstname and age of employees who are aged below 30
# select first_name,age from employees where age= <30;


# get all data of the employees whoose firstname is arun 
# select * from employees where name = 'arun';


# get all the data of employees having salary 20k or above
# select * from employees where salary >= 20000;


# mysql has != and =

        #      != , <> are known as not equal to 
# select * from employees where age != 32;
# select * from employees where age <> 32;


#   operators
#  =============

#      AND   OR
#   ====================

# select * from employees where age >= 22 and gender = 'male';

# select * from employees where age >= 22  or gender != 'male';

# select * from employees where age > 25 and age < 32;

#       between
#  ==========================

# select * from employees where age between 25 and 32;



# orderby
# limit
# aggregrate functions   - sum(),count(),max(),min(),avg()

# foreign key



#         order by
#     ===============

#  it is used to sort the result set of a query in either ascending or descing order

#  select * from employees  order by age ;

#   ASC  / DESC 

# select * from employees order by age desc;

# select first_name ,age from employees order by first_name ;





"""
create a db named Student_db with table academics
table should contain
id
name
age(int)
place
email
mark(out of hundred) int
gender

"""

#      AGGREGRATE FUNCTIONS
#    ========================= 


# select count(*) as female_count from academics where gender = "female";

# select sum(mark) as total_marks from academics;

# select count(*) as 80_above from academics where mark > 80;

# select avg(age) as mean_age from academics;

# select avg(mark) as mean_mark from academics where gender = 'male';

# select max(marks) from academics;
# select min(marks) from academics;

#   get the name from table who has maximum mark
# select name,mark from academics order by mark desc limit 1;

#     it will display all the students who has maximum mark 
# select name,mark from academics where mark = (select max(mark) from academics);

# select name , mark from academics where mark = (select min(mark) from academics );

#   display the name and age of oldest students

# select name ,age from academics order by age desc;
# select name ,age from academics where age = (select max(age) from academics);

# select name from academics where name like 'v%' ; 
# select name from academics where name clike '%a';




#    foreign key
#  ================

#  A Primary key uniquely identifies each row within a single database table 
#  Foreign Key links data between two tables by referencing the primary key of another table


#   relationships
#  ================

#  one to many
#  one to one
#  many to many
#  many to one



#      joins  (inner join - mostly used)
#   =============

# left join - all rows from the left table,plus matched rows from the right table
        #     unmatched right rows return NULL
        
# right join - all rows from the right table ,plus matched rows from the left table

# inner join  - only rows that have matching values in both tables

# outer join - all rows and records from both tables
