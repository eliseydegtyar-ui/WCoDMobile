from os.path import join
from pythonforandroid.recipe import CompiledComponentsPythonRecipe
from pythonforandroid.toolchain import current_directory


class PygameCeRecipe(CompiledComponentsPythonRecipe):
    version = "2.5.3"
    url = "https://github.com/pygame-community/pygame-ce/archive/refs/tags/{version}.tar.gz"
    site_packages_name = "pygame-ce"
    name = "pygame-ce"

    depends = ["sdl2", "sdl2_image", "sdl2_mixer", "sdl2_ttf", "setuptools", "jpeg", "png"]
    call_hostpython_via_targetpython = False
    install_in_hostpython = False

    def prebuild_arch(self, arch):
        super().prebuild_arch(arch)
        with current_directory(self.get_build_dir(arch.arch)):
            with open("Setup", "w") as f:
                f.write("SDL = -I/usr/include/SDL2 -D_REENTRANT -lSDL2\n")
                f.write("FONT = -lSDL2_ttf\n")
                f.write("IMAGE = -lSDL2_image\n")
                f.write("MIXER = -lSDL2_mixer\n")
                f.write("GFX = -lSDL2_gfx\n")
                f.write("PNG = -lpng\n")
                f.write("JPEG = -ljpeg\n")
                f.write("SCRAP = \n")
                f.write("_sdl2 = \n")

    def get_recipe_env(self, arch):
        env = super().get_recipe_env(arch)
        sdl2_include = join(
            self.ctx.bootstrap.build_dir, "jni", "SDL", "include"
        )
        sdl2_image_include = join(
            self.ctx.bootstrap.build_dir, "jni", "SDL2_image", "include"
        )
        sdl2_mixer_include = join(
            self.ctx.bootstrap.build_dir, "jni", "SDL2_mixer", "include"
        )
        sdl2_ttf_include = join(
            self.ctx.bootstrap.build_dir, "jni", "SDL2_ttf", "include"
        )
        png_include = self.get_recipe("png", self.ctx).get_build_dir(arch.arch)
        jpeg_include = self.get_recipe("jpeg", self.ctx).get_build_dir(arch.arch)

        env["CFLAGS"] += (
            f" -I{sdl2_include} -I{sdl2_image_include}"
            f" -I{sdl2_mixer_include} -I{sdl2_ttf_include}"
            f" -I{png_include} -I{jpeg_include}"
        )
        env["PYGAME_DETECT_AVX2"] = "0"
        env["PYGAME_DETECT_NEON"] = "0"
        return env


recipe = PygameCeRecipe()
