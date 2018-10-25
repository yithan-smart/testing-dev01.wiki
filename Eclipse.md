# What is Eclipse?
Eclipse is a platform that enables us to view and edit remote files within larger projects.
For our purposes, it enables us to open files stored on the server and view and edit them on our local machine. When we save changes, those changes are saved on the server.

## Suggested Method of Operation
Given that you have established a connection to the server, you can access the data you have on the server through your local machine. But this is not mere replication. This is synchronizing what you have on the server with your local machine. That means the following:

**IF I DELETE MY FILES ON ECLIPSE, I AM DELETING MY FILES ON THE SERVER AS WELL.**

Did you read that sentence carefully? If not, please read it again. Now did you internalize it?
Another way to think about it is to consider Eclipse to be like Dropbox or Google Drive, only with the server. 

That being said, Eclipse provides huge advantages. One can edit multiple files simultaneously on their server account. One does not have to worry about synchronization between the local and the server, for this sync happens automatically (with every save). Eclipse also enables running searches for strings that appear in multiple file. For example, if I wish to change the name of a variable in one file, how does that affect other files in the same project (as in SimMobility).

Eclipse can also be used as a solution for people with a non-Linux operating system who do not wish to install a Linux virtual machine on their computer. By installing Eclipse, you can access and edit files that are intended for Linux (such as in SimMobility).

# Installing Eclipse
## Installing Eclipse on a Linux OS
1. Install `sshfs`. Run on terminal:
`sudo apt install sshfs`
2. Create a path on your local computer that you wish to clone your directory on the server. We will call this the `target` directory.
3. On Terminal:
`sshfs <username>@<server_ip>:/path/to/source /path/to/target`
(Reminder: source and target - they are one! Delete something in one, and you delete it in the other)
4. Download Eclipse IDE for C/C++ Linux from website:
`https://www.eclipse.org/downloads/packages/eclipse-ide-cc-linux-developers-includes-incubating-components/heliossr2`
Choose `Linux 64-bit`
5. Unpack zip file. Choose a location that will be permanent.
6. In the Eclipse directory, double click `eclipse`.
7. The workspace launcher will open up. Select the path to the `target`.
8. Right-click the Eclipse icon the Linux launcher. Click `Lock to Launcher`. this will enable you to open the platform easily.
9. In Eclipse on the upper-left corner, click the icon that highlights as `New`.
10. `Project`
11. `C/C++`
12. `C++ Project`
13. Select the folder you wish to trun into a project (such as SimMobility).
14. Select your operating system.

