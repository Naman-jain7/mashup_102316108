import streamlit as st
import os
import re
import shutil
import zipfile
import smtplib
from email.message import EmailMessage
from helper import download_video, process_audio

def send_mail(receiver_email, zip_path):
    sender_email="nj323875@gmail.com"
    sender_password='hqxx ckup ncbn qrka'

    msg = EmailMessage()
    msg['From']=sender_email
    msg['To']=receiver_email
    msg['Subject']='Your Mashup File'

    msg.set_content('here is you mashup file')

    with open(zip_path,'rb') as f:
        file_data=f.read()
        file_name=os.path.basename(zip_path)
    
    msg.add_attachment(file_data, maintype='application', subtype='zip',filename=file_name)

    with smtplib.SMTP_SSL('smtp.gmail.com',465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)

def check_email(email):
    pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

st.title('Youtube mashup generator')

if st.button('Submit'):
    if not singer:
        st.error('singer name is needed')
    elif not check_email(email):
        st.error('Invalid email')
    else:
        try:
            os.makedirs('downloads',exist_ok=True)

            download_video(singer, int(num_videos))
            output_mp3='mashup.mp3'
            process_audio(int(duration), output_mp3)
            zip_filename='mashup.zip'
            with zipfile.ZipFile(zip_filename, 'w') as zipf:
                zipf.write(output_mp3)
            
            send_mail(email, zip_filename)

            st.success('mashup created and sent to your email')
        
        except Exception as e:
            st.error(f'error: {e}')
        
        finally:
            shutil.rmtree('downloads', ignore_errors=True)
            if os.path.exists('mashup.mp3'):
                os.remove('mashup.mp3')
            if os.path.exists('mashup.zip'):
                os.remove('mashup.zip')
            