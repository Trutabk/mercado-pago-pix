from setuptools import setup, find_packages

setup(
    name="mercado-pago-pix-utils",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "mercadopago>=2.0.0"
    ],
    author="Seu Nome",
    author_email="seu@email.com",
    description="Função reutilizável para gerar Pix com Mercado Pago",
    url="https://github.com/Trutabk/mercado-pago-pix",  # Substitua depois
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)
