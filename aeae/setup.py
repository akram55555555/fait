from setuptools import setup

setup(
    name='tracking-app',
    version='1.0.0',
    install_requires=[
        'Flask==3.0.0',
        'requests==2.31.0',
        'user-agents==2.2.0',
        'python-dotenv==1.0.0',
        'gunicorn==21.2.0',
    ],
)
