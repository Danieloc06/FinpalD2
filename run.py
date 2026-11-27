from finpal.api_gateway import create_app
if __name__ == "__main__":
    create_app().run(debug=False, port=5000) # calls the "api_gateway" "create_app()" function.