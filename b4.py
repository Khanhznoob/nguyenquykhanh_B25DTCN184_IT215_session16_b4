from sqlalchemy import Column, ForeignKey, Integer,String
from sqlalchemy.orm import declarative_base,relationship
 

Base = declarative_base()


class StudentModel(Base):
    __tablename__ = "student"

    id= Column(Integer,primary_key=True)
    full_name = Column(String(100),nullable=False)
    email= Column(String(100),nullable=False,unique=True)
    courses = relationship("CourseModel", secondary="enrollment", back_populates="students")


class CourseModel(Base):
    __tablename__ = "course"

    id= Column(Integer,primary_key=True)
    name = Column(String(100),nullable=False)
    students = relationship("StudentModel", secondary="enrollment", back_populates="courses")


class EnrollmentModel(Base):
    __tablename__ = "enrollment"

    id= Column(Integer,primary_key=True)
    student_id = Column(Integer,ForeignKey("student.id"),nullable=False)
    course_id= Column(Integer,ForeignKey("course.id"),nullable=False)
