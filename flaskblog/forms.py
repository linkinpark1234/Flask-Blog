from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField,BooleanField #class
from wtforms.validators import DataRequired,Length,Email,EqualTo,ValidationError
from flaskblog.models import User

class RegistrationForm(FlaskForm):  #Registration class inherited from FlaskForm class ------------------ registration form 
    username=StringField('Username',validators=[DataRequired(),Length(min=2,max=20)]) # username is a feild , 
    # username is class attribut and Username is a label in the feild 
    email=StringField('Email',validators=[DataRequired(),Email()])
    password=PasswordField('Password',validators=[DataRequired()])
    confirm_password=PasswordField('Confirm Password',validators=[DataRequired(),EqualTo('password')])
    submit=SubmitField('Sing Up')

    def validate_username(self,username):
        user=User.query.filter_by(username=username.data).first()
        if user:
            raise ValueError('That username is taken, please choose a different one')
        
    def validate_email(self,email):
        user=User.query.filter_by(email=email.data).first()
        if user:
            raise ValueError('That email is taken, please choose a different one')

class LoginForm(FlaskForm):  #Registration class inherited from FlaskForm class ------------------ login form 
    # username=StringField('Username',validators=[DataRequired(),Length=(min=2,max=20)]) # username is a feild , 
    # # username is class attribut and Username is a label in the feild 
    email=StringField('Email',validators=[DataRequired(),Email()])
    password=PasswordField('Password',validators=[DataRequired()])
    # confirm_password=PasswordField('Confirm Password',DataRequired(),EqualTo('password'))
    remember=BooleanField('Remember Me')
    submit=SubmitField('Login')

 