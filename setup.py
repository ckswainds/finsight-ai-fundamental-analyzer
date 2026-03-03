from setuptools import setup, find_packages

setup(
	name="finsight_ai_fundamental_analyzer",
	version="0.1.0",
	description="Production-grade financial fundamental analysis AI platform.",
	author="Chandan Kumar Swain",
	author_email="ckswainds@gmail.com",
	packages=find_packages(where="src"),
	package_dir={"": "src"},
	include_package_data=True,
	install_requires=[],  
	python_requires=">=3.12",
	classifiers=[
		"Programming Language :: Python :: 3",
		"License :: OSI Approved :: MIT License",
		"Operating System :: OS Independent",
	],
)
