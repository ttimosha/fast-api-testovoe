FROM python:3.13

ENV PYTHONUNBUFFERED 1

RUN pip install --upgrade pip

RUN mkdir /redistest

WORKDIR /redistest

COPY requirements.txt requirements.txt

RUN pip install -r requirements.txt

ADD . /redistest/