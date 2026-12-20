from grizlly_cli.utilities.OrderHandler import is_valid_order_action, order_status_messages
import json
from argparse import Namespace
from os import environ

from dotenv import load_dotenv
from requests import Response, request

from grizlly_cli.utilities.ErrorHandler import is_error_detected, retrieve_error_message, error_cases

load_dotenv()

grizzly_api_key = environ.get("GRIZZLY_API_KEY")

class ApiHandler:
    def __init__(self):
        self.static_methods = {
            'init': self.provide_api_key,
            'i': self.provide_api_key, 
            'service-list': self.get_available_services,
            'sl': self.get_available_services,
            'country-list': self.get_available_countries,
            'cl': self.get_available_countries,
            'topup-wallet': self.set_static_usdt_address,
            'tw': self.set_static_usdt_address,
            'active-activations': self.get_active_activations_list,
            'aa': self.get_active_activations_list,
            'balance': self.get_current_balance,
            'bal': self.get_current_balance
        }
        
        self.dynamic_methods = {
            'get-service-price': self.get_current_service_prices,
            'gsp': self.get_current_service_prices,
            'request-number': self.request_service_number,
            'rn': self.request_service_number,
            'get-status': self.get_activation_status,
            'gs': self.get_activation_status,
            'change-status': self.alter_activation_status,
            'chs': self.alter_activation_status
        }
        
        self.__request_url_base = f'https://api.grizzlysms.com/stubs/handler_api.php?api_key={grizzly_api_key}'

    def provide_api_key(self):
        try:
            user_input_key = input("Provide your API-key for grizzly-sms: ")
            
            if grizzly_api_key:
                final_decision = input("Are you certain you want to change your already existing API-key ?")

                if final_decision.lower() == "no":
                    print("API-key change Aborted.")
                    return
        
            with open('.env', 'w') as file:
                file.write(f"export GRIZZLY_API_KEY={user_input_key}")
        
            print("The API-key has been successfully saved.")
        except Exception as error:
            print("Error occured while providing api key:", error)
        
    def get_available_countries(self):
        
        request_response = self.__retrieve_country_list()
        
        with open("countries.json", "w") as file:
            json.dump(request_response.json(), file, indent=3)
        
        for key, value in request_response.json().items():
            print(f'Country Name: {value['eng']}, Grizzly-SMS key: {key}\n')

    def get_available_services(self):
        try:
            request_response = self.__retrieve_services_list()
            
            with open("services.json", "w") as file:
                json.dump(request_response.json(), file, indent=3)

            for service in request_response.json()['services']:
                print(f"Service Name: {service['name']}\nGrizzlySMS Service-Code:{service['code']}\n")
            
            print("The list with services has been saved in services.json")
            
            return request_response.json()

        except Exception as err:
            print("available services error:", err)


    def get_current_balance(self):
        try:
            GET_CURRENT_BALANCE = f"{self.__request_url_base}&action=getBalance"

            request_response = request(method="GET", url=GET_CURRENT_BALANCE)

            self.__handle_internal_error(request_response)

            balance_response = request_response.text
            
            print(f"Your balance is: {float(balance_response.split("ACCESS_BALANCE:")[1])}$")
        
        except Exception as error:
            print("Balance retrieval error: ", error)

    def get_active_activations_list(self):
        try:
            GET_ACTIVE_ACTIVATIONS = f"{self.__request_url_base}&action=getActiveActivations"

            request_response = request(method="GET", url=GET_ACTIVE_ACTIVATIONS)

            self.__handle_internal_error(request_response)
            
            jsoned_response = request_response.json()

            if jsoned_response is None:
                print("No activations are active yet !")
                return
        
            for activation in jsoned_response:
                print("Activation ID: ", activation["activationId"])
                print("Activation Cost: ", activation["activationCost"], "$")
                print("Activation status: ", activation['activationStatus'], "\n")
                print("Country of the phone number: ", activation['countryName'])
                print("Code of the country of the phone number: ", activation['countryCode'])
                print("Phone number: ", activation["phoneNumber"], "\n")
                print("Can get multiple SMS: ", bool(int(activation["canGetAnotherSms"])), "\n")
                print("SMS Code: ", activation['smsCode'] if len(activation['smsCode']) > 0 else "No code has been sent yet")
                print("SMS Text: ",  activation['smsText'] if len(activation['smsText']) > 0 else "No message has been sent yet.")
                print("Purchase Time: ", activation["activationTime"], "\n")
        except Exception as error:
            print("Error occured while retrieving activation list", error)
    
    def set_static_usdt_address(self):
        try:
            STATIC_WALLET_FOR_TOP_UP = f"https://api.grizzlysms.com/public/crypto/wallet?api_key={grizzly_api_key}&coin=usdt&network=tron"

            request_response = request(method="GET", url=STATIC_WALLET_FOR_TOP_UP)
            
            self.__handle_internal_error(request_response)

            print(f"Your address on Tron Blockchain-Network for top-up of your Grizzly-SMS account\n\nAddress:{request_response.json()['wallet_address']}")
        
        except Exception as error:
            print("Static error for TRON occured an error", error)
            
    # methods requiring parameter
    # private methods for retrieval of information for calling the methods
    def __handle_internal_error(self, request_response:Response):
        if is_error_detected(request_response.text):
                error_msg = retrieve_error_message(request_response.text)
                raise Exception(error_msg)

    def __find_country_code_by_name(self, country_name:str):
        service_list_request = self.__retrieve_services_list()            
        self.__handle_internal_error(service_list_request)
        
        for value in self.__retrieve_country_list().json().values():
            if value['eng'].lower() == country_name.lower():
                return int(value['id'])
        
        return None


    def __find_country_name_by_code(self, country_code:int):
        try:
            service_list_request = self.__retrieve_services_list()            

            self.__handle_internal_error(service_list_request)

            country_list = self.__retrieve_country_list().json()
            
            for value in country_list.values():
                if value['id'] == country_code:
                    return int(value['eng'])
            
            return None
        except Exception as error:
            print("Met an error while trying to find country code:", error)
    
    
    def __find_service_code_by_name(self, country_name):
        try:
            service_list_request = self.__retrieve_services_list()

            self.__handle_internal_error(service_list_request)
            
            for service in service_list_request.json()['services']:
                if service['name'].lower() == country_name.lower():
                    return service['code']
        
            return None
        except Exception as error:
            print("Met an error while trying to find service code:", error)
    
    def __retrieve_country_list(self)->Response:
        try:
            GET_COUNTRIES_ENDPOINT = f"{self.__request_url_base}&action=getCountries"
    
            request_response = request(method="GET", url=GET_COUNTRIES_ENDPOINT)
        
            return request_response
        except Exception as error:
            print("Met an error while trying to retrieve the country list.")
    
    def __retrieve_services_list(self)->Response:
        try:
            GET_SERVICES_ENDPOINT = f"{self.__request_url_base}&action=getServicesList"

            request_response = request(method="GET", url=GET_SERVICES_ENDPOINT)
        
            return request_response
        except Exception as error:
            print("Met an error while trying to retrieve the services list.")
    
    def handle_parameter_methods(self, args:Namespace, method_name:str):
        try:
            country_code:int = self.__find_country_code_by_name(args.country) if args.country else args.country_code
            service_code:str = self.__find_service_code_by_name(args.service) if args.service else args.service_code
            
            if method_name == 'request-number' or method_name == 'rn':
                print("Requesting a number...")
                self.dynamic_methods[method_name](service_code, country_code, args.max_price, args.min_price, args.excluded_vendors_ids, args.excluded_phone_prefixes, args.allowed_vendors_ids)

            if method_name == 'get-service-price' or method_name == 'gsp':
                print("Retrieving a service-price details...")
                self.dynamic_methods[method_name](service_code, country_code, args.min_price, args.max_price)

            if method_name == 'change-status' or method_name == 'chs':
                print("Changing activation status...")
                self.dynamic_methods[method_name](args.status_number, args.activation_id)

            if method_name == 'get-status' or method_name == 'gs':
                print("Getting activation status...")
                self.dynamic_methods[method_name](args.activation_id)
                
        except Exception as error:
            print("Error occured while executing dynamic method: ", error)
    
    @staticmethod
    def __check_is_price_in_range(self, min_price:float | None, max_price:float | None, service_price:float):
        is_in_range:bool= False
        
        if not min_price and not max_price:
            is_in_range=True
            return is_in_range
        
        if min_price and not max_price:
            is_in_range = min_price <= service_price
        
        if not min_price and max_price:
            is_in_range = service_price <= max_price
        
        if min_price and max_price:
            
            if min_price <= service_price and service_price <= max_price:
                is_in_range = True
        
        return is_in_range
    
    @classmethod
    def __check_is_vendors_price_in_range(self, vendors_offers:dict, min_price:float | None, max_price:float | None) -> list[str]:
        matched_vendors:list[str]=[]
        
        for vendor_id, provider_offer_data in vendors_offers.items():
            for vendor_price in provider_offer_data['price']:
                is_in_range = self.__check_is_price_in_range(self, min_price, max_price, vendor_price)
            
                if is_in_range:
                    matched_vendors.append(vendor_id)
        
        return matched_vendors
    
    def __display_service_price_data(self, country_code:str, service_data:dict, providers:list[int] | None):
            
            country_name = self.__retrieve_country_list().json()[country_code]['eng']
                        
            print(f"Offers for numbers from {country_name}")
        
            print(f"Average Price: {service_data['price']}$\nAmount of available numbers: {service_data['count']}\n")
            
            if providers and len(providers) > 0:
                print(f"Vendors offers from {country_name}: \n")
                
                for provider_id in providers:
                    print(f'Provider Id: {provider_id}')
                    print(f'Amount of available numbers: {service_data['providers'][provider_id]['count']}')
                    print(f"Vendor's Prices for number: {(service_data['providers'][provider_id]['price'])}\n")
                    
            print("====================================================\n")
                        
    def get_current_service_prices(self, service:int, country:int | None, min_price: float | None, max_price: float | None):
        try:
            if not service:
                raise Exception("Cannot perform any action if service is unknown.")

            GET_CURRENT_SERVICE_PRICE = (
                f"{self.__request_url_base}&action=getPricesV3&service={service}{f'&country={country}' if country else ""}")
            
            service_price_request = request(method="GET", url=GET_CURRENT_SERVICE_PRICE)

            self.__handle_internal_error(service_price_request)
            
            request_response = service_price_request.json()
            
            for country_code in request_response:
                is_price_in_range = False
                service_data = request_response[country_code][f'{service}']  
                
                matched_vendors = self.__check_is_vendors_price_in_range(service_data['providers'], min_price, max_price) if service_data.get('providers') else []
                
                is_price_in_range = len(matched_vendors) > 0 if service_data.get('providers') else self.__check_is_price_in_range(self, min_price, max_price, float(service_data.get('price')))
                
                if not is_price_in_range:
                    continue
                
                self.__display_service_price_data(country_code, service_data, matched_vendors)    
            
        except Exception as error:
            print('Error occured while retriving service prices', error)
    
    
    ## Phone number request
    def request_service_number(self,
        service:str,
        country:int,
        max_price:float,
        min_price:float,
        except_provider_ids,
        phone_exception,
        provider_ids):
        try:
            NUMBER_REQUEST_ENDPOINT = f"{self.__request_url_base}&action=getNumberV2&service={service}&country={country if country else "any"}&enable_mutations=true"
            
            if min_price:
                NUMBER_REQUEST_ENDPOINT += f'&minPrice={min_price}'
                
            if max_price:
                NUMBER_REQUEST_ENDPOINT += f'&maxPrice={max_price}'
            
            if provider_ids:
                NUMBER_REQUEST_ENDPOINT += f'&providerIds={provider_ids}'    
            
            if except_provider_ids:
                NUMBER_REQUEST_ENDPOINT += f'&exceptProviderIds={except_provider_ids}'
                
            if phone_exception:
                NUMBER_REQUEST_ENDPOINT += f'&phoneException={phone_exception}'
                
            request_response = request(method="GET", url=NUMBER_REQUEST_ENDPOINT)

            self.__handle_internal_error(request_response)

            jsoned_response = request_response.json()

            country_name = self.__find_country_name_by_code(int(jsoned_response['countryCode']))

            print("Activation number successfully purchased !")
            print("Activation ID: ", jsoned_response["activationId"], "\n")
            print("Activation Cost: ", jsoned_response["activationCost"], "\n")
            print("Country of the phone number", country_name, "\n")
            print("Phone number: ", jsoned_response["phoneNumber"], "\n")
            print("Can get multiple SMS", bool(int(jsoned_response["canGetAnotherSms"])), "\n")

            print("Purchase Time: ", jsoned_response["activationTime"], "\n")
            print("Activation Ends in: ", jsoned_response["activationEnd"], "\n")
            print("Activation Cancel Time: ", jsoned_response["activationCancel"])
        
        except Exception as error:
            print("Error occured while requesting service number:", error)

    def alter_activation_status(self, status, _id):
        try:
            
            if is_valid_order_action(status) == False:
                raise Exception("Invalid action code has been provided. Check grizzly-cli [any-command] --help to see the codes value.")
                
            ACTIVATION_STATUS_ALTER_ENDPOINT = f"{self.__request_url_base}&action=setStatus&status={status}&id={_id}&enable_mutations=true"

            request_response = request(
                method="GET", url=ACTIVATION_STATUS_ALTER_ENDPOINT
            )

            self.__handle_internal_error(request_response)
            
            print(order_status_messages[request_response.text])
        
        except Exception as error:
            print("Error occured while changing activation status: ", error_cases[error] if is_error_detected(error) else error)

    def get_activation_status(self, _id):
        try:
            ACTIVATION_STATUS_RETRIEVE_ENDPOINT = f"{self.__request_url_base}&action=getStatusV2&id={_id}"

            request_response = request(method="GET", url=ACTIVATION_STATUS_RETRIEVE_ENDPOINT)

            self.__handle_internal_error(request_response)

            json_response = request_response.json();
            
            print("Activation Status: ", json_response['verificationType'])
            
            if json_response.get('sms'):
                print("Received at: ", json_response['sms']['dateTime'])
                print("Activation code: ", json_response['sms']['code'])
            
        except Exception as error:
            print("Error occured while retrieving activation status: ", error)