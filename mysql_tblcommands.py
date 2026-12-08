
# table creation and operations on mysql workbench

# create database MovieStreamDB;
# use MovieStreamDB;
# create table movies(Movie_id int primary key ,
#                     Movie_Name varchar(20),
#                     Genre varchar(20),
#                     Languag varchar(30),
#                     Rating float,
#                     Duration_min int,
#                     Release_year int);
 
# insert into movies(Movie_id,Movie_Name,Genre,Languag,Rating,Duration_min,Release_year)values
#                                                  (101,'Leo','action','tamil',8.2,164,2023),
#                                                  (102,'premalu','romance','malayalam',8.5,156,2024),
#                                                  (103,'kgf','action','kannada',8.4,168,2018),
#                                                  (104,'drishyam','thriller','malayalam',8.6,160,2013),
#                                                  (105,'jawan','action','hindi',7.4,169,2023),
#                                                  (106,'96','romance','tamil',8.5,158,2018);
                                                 
# select * from movies;                                                 
# select Movie_name,Rating from movies;
# select distinct languag from movies;
# select * from movies limit 3;
# select * from movies;
# select * from movies order by  rating  desc limit 2;
# select * from movies where rating > 8.0;
# select * from movies where release_year > 2020;
# select * from movies where genre = 'action';
# select * from movies order by rating desc;
# select * from movies order by release_year;      
# select max(rating) as max_rating  from movies;   
# select min(duration_min) as min_duration from movies;
# select avg(rating) as avg_rating from movies;
# select genre,count(*) as total_movies from movies group by genre;
# select languag,avg(rating) as average_rating from movies group by languag;
# select genre,count(*) as total_movies from movies group by genre having count(*) > 1;
# select languag,count(*) as max_movies from movies group by languag having count(*) > 1;
           
                     