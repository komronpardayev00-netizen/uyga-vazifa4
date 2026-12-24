with open("baholar.txt", "r") as f:
    otgan = open("otgan.txt", "w")
    qoldi = open("qoldi.txt", "w")

    for qator in f:
        ism, ball = qator.strip().split(",")

        if int(ball) > 70:
            otgan.write(qator)
        else:
            qoldi.write(qator)

    otgan.close()
    qoldi.close()