{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyP2Bp3L0k8JV7p/l8blRuck",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/kadiyalajyothish/hackathon-project1/blob/main/KADIYLA_SAIJYOTHISHCHAND_20260210.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 21,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "NiKwUsyMyCi1",
        "outputId": "0f4b7ee9-af0f-4db1-9a17-f4762ba8a442"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "10.8\n",
            "<class 'float'>\n",
            "139910635113456\n",
            "25.0\n",
            "<class 'float'>\n",
            "0.689\n",
            "340.0\n",
            "<class 'float'>\n",
            "0.0962\n"
          ]
        }
      ],
      "source": [
        "# float  object  demo  program (Home  work)\n",
        "a = 10.8\n",
        "print(a)        #ANS = 10.8\n",
        "print(type(a))  #ANS = <class 'float'>\n",
        "print(id(a))    #ANS = 0.689\n",
        "b = 25.\n",
        "print(b)        #ANS = 25.0\n",
        "print(type(b))  #ANS = <class 'float'>\n",
        "c = .689\n",
        "print(c)        #ANS = 0.689\n",
        "d = 3.4E2\n",
        "print(d)        #ANS = 340.0\n",
        "print(type(d))  #ANS = <class 'float'>\n",
        "e = 9.62e-2\n",
        "print(e)        #ANS = 0.0962\n",
        "\n",
        "#print(9.8.2) GIVES YOU THE ERROR"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# complex object demo program\n",
        "a = 3 + 4j\n",
        "print(a)              #ANS = (3+4j)\n",
        "print(type(a))        #ANS = <class 'complex'>\n",
        "print(id(a))          #ANS = 139910635110768\n",
        "print(a . real)       #ANS = 3.0\n",
        "print(a . imag)       #ANS = 4.0\n",
        "print(type(a . real)) #ANS = <class 'float'>\n",
        "print(type(a . imag)) #ANS = <class 'float'>"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "RlrW3-6Hyvgx",
        "outputId": "62e15e72-a1ca-4cac-9742-b3526fd465ff"
      },
      "execution_count": 22,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "(3+4j)\n",
            "<class 'complex'>\n",
            "139910635112592\n",
            "3.0\n",
            "4.0\n",
            "<class 'float'>\n",
            "<class 'float'>\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# Find outputs (Home work)\n",
        "a = 6j\n",
        "print(a)        #ANS = 6j\n",
        "print(type(a))  #ANS = <class 'complex'>\n",
        "print(a.real)   #ANS = 0.0\n",
        "print(a.imag)   #ANS = 6.0\n",
        "#print(5 + j6)  #ANS = ERROR\n",
        "#print(3 + 4i)  #ANS = ERROR\n",
        "#print(4+j)     #ANS = ERROR\n",
        "print(4 + 1j)   #ANS = (4+1j)\n",
        "print(4 + 0j)   #ANS = (4+0j)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "ylR-BaHwy0Os",
        "outputId": "4b7ec729-e816-47d6-cfbb-dce838005061"
      },
      "execution_count": 23,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "6j\n",
            "<class 'complex'>\n",
            "0.0\n",
            "6.0\n",
            "(4+1j)\n",
            "(4+0j)\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# bool object demo program  (Home  work)\n",
        "a = True\n",
        "print(a)                  #ANS = True\n",
        "print(type(a))            #ANS = <class 'bool'>\n",
        "print(id(a))              #ANS = 1010\n",
        "b = False\n",
        "print(b)                  #ANS = False\n",
        "print(type(b))            #ANS = <class 'bool'>\n",
        "print(True + True)        #ANS = 2\n",
        "print(True + False)       #ANS = 1\n",
        "print(False + True)       #ANS = 1\n",
        "print(False + False)      #ANS = 0\n",
        "print(True + True + True) #ANS = 3\n",
        "print(25 + 10.8 + True)   #ANS = 36.8\n",
        "print(True > False)       #ANS = True\n",
        "print(True)               #ANS = True\n",
        "print(False)              #ANS = False\n",
        "#print(true)              #ANS = ERROR\n",
        "#print(false)             #ANS = ERROR"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "bfu1Kq_80RhT",
        "outputId": "f5963546-d1fc-4d25-ba57-5a3ff115e257"
      },
      "execution_count": 24,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "True\n",
            "<class 'bool'>\n",
            "10557792\n",
            "False\n",
            "<class 'bool'>\n",
            "2\n",
            "1\n",
            "1\n",
            "0\n",
            "3\n",
            "36.8\n",
            "True\n",
            "True\n",
            "False\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# Find  outputs (Home  work)\n",
        "a = 0O6247\n",
        "print(a)        #ANS = 3239\n",
        "print(type(a))  #ANS = <class 'int'>\n",
        "print(id(a))    #ANS = 1010\n",
        "b = 0o6247\n",
        "print(id(b))    #ANS = 1010\n",
        "print(b)        #ANS = 3239\n",
        "c = 3239\n",
        "print(c)        #ANS = 3239\n",
        "print(id(c))    #ANS = 1010\n",
        "#print(0o9248)  #ERROR"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "0_CipsRx1Bh2",
        "outputId": "821df92d-095d-433e-a80b-b32a148469cb"
      },
      "execution_count": 25,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "3239\n",
            "<class 'int'>\n",
            "139910635113360\n",
            "139910635112176\n",
            "3239\n",
            "3239\n",
            "139910635113552\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# Find  outputs  (Home  work)\n",
        "a = 0XA7B9\n",
        "print(a)        #ANS = 42937\n",
        "print(type(a))  #ANS = <class 'int'>\n",
        "b = 0xBEEF\n",
        "print(b)        #ANS = 48879\n",
        "#print(A7B9)\n",
        "print('A7B9')   #ANS = A7B9\n",
        "#print(0XBEER)\n",
        "#print(0XHYD)\n",
        "#print(0xA7G9B)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "_ChYHgBn14cu",
        "outputId": "316560fc-a547-417f-87de-e0c49eaeb327"
      },
      "execution_count": 26,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "42937\n",
            "<class 'int'>\n",
            "48879\n",
            "A7B9\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [],
      "metadata": {
        "id": "pUiZeFRt2U7Y"
      },
      "execution_count": 26,
      "outputs": []
    }
  ]
}