print("===== HE THONG SANG LOC TIEN PHAU THUAT =====")

try:
    patient_age = int(input(
        "Nhap tuoi benh nhan (Vi du: 45): "
    ))

    systolic_blood_pressure = int(input(
        "Nhap huyet ap tam thu mmHg (Vi du: 120): "
    ))

    blood_sugar = int(input(
        "Nhap duong huyet mg/dL (Vi du: 110): "
    ))

    if (
        patient_age < 0
        or systolic_blood_pressure < 0
        or blood_sugar < 0
    ):
        print("Du lieu nhap vao khong hop le")

    else:

        if patient_age < 75:

            if 90 <= systolic_blood_pressure <= 140:

                if blood_sugar < 150:

                    print("\n===== KET QUA =====")
                    print("DU DIEU KIEN PHAU THUAT")

                else:

                    print("\n===== KET QUA =====")
                    print("TU CHOI PHAU THUAT")
                    print("Ly do: Duong huyet vuot nguong an toan")

            else:

                print("\n===== KET QUA =====")
                print("TU CHOI PHAU THUAT")
                print("Ly do: Huyet ap tam thu ngoai gioi han 90 - 140 mmHg")

        else:

            print("\n===== KET QUA =====")
            print("TU CHOI PHAU THUAT")
            print("Ly do: Tuoi benh nhan phai duoi 75")


except ValueError:

    print("Du lieu nhap vao khong hop le")