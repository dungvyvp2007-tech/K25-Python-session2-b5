try :
    patient_name = input('Nhập họ và tên bệnh nhân: ')
    patient_age = int(input('Nhập tuổi bệnh nhân: '))
    SpO2_level = float(input('Nhập nồng độ oxy trong máu bệnh nhân: '))
    heart_rate = int(input('Nhập nhịp tim bệnh nhân: '))
    has_insurance = input("- Bạn có thẻ Bảo hiểm y tế không? (Nhập 'Yes' hoặc 'No'): ").lower().strip() == "yes"

    triage_status = ""
    if SpO2_level < 0 or heart_rate < 0 :
        print('Không hợp lệ!')
    elif SpO2_level < 90 or heart_rate > 120 :
        triage_status='Báo động ĐỎ'
    elif 90<= SpO2_level <=95 or 100<= heart_rate <= 120 :
        triage_status='Báo động Vàng'
    else:
        triage_status='Xanh'


    base_fee = 500000
    prepayment_amount = 0
    if patient_age < 6 or patient_age >=80 :
        prepayment_amount = 0
    elif has_insurance :
        prepayment_amount = base_fee * 0.5
    else:
        prepayment_amount = base_fee

except ValueError:
    print('Không hợp lệ!')

print('\n----------------------- PHIẾU KHÁM BỆNH ĐIỆN TỬ ----------------------\n')
print(f'Họ tên bệnh nhân                : {patient_name}',type(patient_name))
print(f'Tuổi bệnh nhân                  : {patient_age}',type(patient_age))
print(f'Nồng độ oxy trong máu bệnh nhân : {SpO2_level} - {triage_status}',type(SpO2_level))
print(f'Nhịp tim bệnh nhân              : {heart_rate}',type(heart_rate))
print(f"Bảo hiểm y tế                   : {'Có BHYT' if has_insurance else 'Không có BHYT'}")
print(f'Viện phí bệnh nhân              : {prepayment_amount} VNĐ',type(prepayment_amount))
print('-------------------------------------------------------------------------')
