from setuptools import Distribution, find_packages, setup


class BinaryDistribution(Distribution):
  def has_ext_modules(self):
    return True


setup(
  name="OpenSeesPpy",
  version="0.1.7",
  packages=find_packages(where="src"),
  package_dir={"": "src"},
  include_package_data=True,
  package_data={"OpenSeesPpy": ["*.pyd", "*.so"]},
  distclass=BinaryDistribution,
  zip_safe=False,
)
