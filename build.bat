@echo off
echo ========================================
echo  SmartTrip - Build Script
echo ========================================

if "%CATALINA_HOME%"=="" (
    echo ERROR: CATALINA_HOME is not set.
    echo Please set CATALINA_HOME to your Apache Tomcat directory.
    echo Example: set CATALINA_HOME=C:\apache-tomcat-10.1.20
    exit /b 1
)

if not exist "WEB-INF\classes" mkdir "WEB-INF\classes"

echo Compiling GenerateItineraryServlet.java ...
javac -encoding UTF-8 -cp "%CATALINA_HOME%\lib\servlet-api.jar" -d WEB-INF\classes src\main\java\com\smarttrip\GenerateItineraryServlet.java

if %ERRORLEVEL% NEQ 0 (
    echo BUILD FAILED
    exit /b 1
)

echo.
echo BUILD SUCCESSFUL!
echo.
echo Deploy: Copy this folder to %%CATALINA_HOME%%\webapps\SmartTrip\
echo Then start Tomcat and visit: http://localhost:8080/SmartTrip/
echo.
