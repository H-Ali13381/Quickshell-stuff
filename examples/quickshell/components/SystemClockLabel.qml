import QtQuick
import Quickshell

Item {
    id: root

    property string format: "hh:mm:ss"
    property color textColor: "#ead8b7"
    property int pixelSize: 24
    property bool showSeconds: true

    implicitWidth: label.implicitWidth
    implicitHeight: label.implicitHeight

    SystemClock {
        id: clock
        precision: root.showSeconds ? SystemClock.Seconds : SystemClock.Minutes
    }

    Text {
        id: label
        anchors.centerIn: parent
        text: Qt.formatDateTime(clock.date, root.format)
        color: root.textColor
        font.pixelSize: root.pixelSize
        font.bold: true
    }
}
