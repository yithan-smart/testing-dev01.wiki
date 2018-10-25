- Build SimMobility in debug mode, explained [here](https://github.com/smart-fm/simmobility/wiki/New-Developers'-Guide#bulding-from-linux-terminal)
- Use `gdb`: instead of running `./Debug/SimMobility_Medium [.xml input files]` you run `gdb --args ./Debug/SimMobility_Medium [.xml input files]`
- The gbd prompt will open
- Write `r` and press enter to start the execution
- When SimMobility crashes, you will see a detailed error explanation. Report it when you ask for help.
- Type `bt` (which stands for backtrace) and press enter. The sequence of function calls will be written. Report also this backtrace when you ask for help

- When debugging, you can also insert a break-point, to let you know if the system reaches a certain function.
Type `b <name-of-file>:<line-number>`
Notice that you need merely to type in file name, no need for full path. `gdb` is smart, and will figure out the path for you!

### Colored gdb
If having all the text in the same plain colour causes you a headache and you would like an easier interface when you dig into the backtrace, you can set up a coloured output for gdb.
- Save [this file](https://raw.githubusercontent.com/RAttab/dotfiles/master/colors.gdb) into `~/.gdbinit` and then execute gdb as usual.