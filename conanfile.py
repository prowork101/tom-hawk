from conan import ConanFile
from conan.tools.cmake import CMakeDeps, CMakeToolchain, cmake_layout

class TomahawkDocs(ConanFile):
    name = "tomahawk_docs"
    version = "1.0.0"
    settings = "os", "compiler", "build_type", "arch"
    def requirements(self):
        self.test_requires("gtest/1.16.0")
    def layout(self):
        cmake_layout(self)
    def generate(self):
        CMakeDeps(self).generate()
        toolchain = CMakeToolchain(self)
        toolchain.user_presets_path = False
        toolchain.generate()
