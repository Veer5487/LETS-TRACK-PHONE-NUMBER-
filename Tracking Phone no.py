import phonenumbers
from phonenumbers import geocoder, carrier, timezone

phone_number1 = phonenumbers.parse("+91 9958788103")
phone_number2 = phonenumbers.parse("+91 9818058836")
phone_number3 = phonenumbers.parse("97189 96911", "IN")
phone_number4 = phonenumbers.parse("74520 13923", "IN")

numbers = [phone_number1, phone_number2, phone_number3, phone_number4]

print("\nPhone Numbers Location\n")

for num in numbers:
    print("Number:", num)
    print(" Location:", geocoder.description_for_number(num, "en"))   # State/City if available
    print(" Carrier :", carrier.name_for_number(num, "en"))          # Operator name
    print(" Timezone:", timezone.time_zones_for_number(num))         # Timezone
    print("-" * 40)

    #LETS TRACK PHONE NUMBER💀
